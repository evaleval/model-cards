"""Command line.

    python -m modelcards build <repo id> ... [--list FILE] [--out DIR] [--no-read] [--set-aside FILE] [--stored DIR]
                                             [--stored-replies] [--registry-commit COMMIT]
    python -m modelcards papers --cards DIR --out NEW_DIR
    python -m modelcards instructions

papers writes a second set of cards from a folder of cards that build made: the papers on a card are read, and what
they state fills the fields that the README left empty (second.py). NEW_DIR must not exist. differences.md in it
lists what the papers state next to each README card.
--list names a file with one repo id per line. --no-read builds the cards without the reading model:
the fields with a part that is read stay empty with the reason "not read in this run".
The cards have no section risks, and since 14 December 2026 no option reads the quotations.
--stored names a folder of cards from an earlier run. The cards are then built again from the Hub record,
config.json and README that run kept. Papers come from the cache of the old pipeline as in every run. --out has
to be another folder. Without a repo id every card of that folder is built.
--stored-replies, together with --stored, also takes the replies of the reading model from that run. The reading
model is not asked and no key is needed. Every reply goes through the checks of today's code again.
--registry-commit names the commit of EvalEval's registry that the run looks its ids up in, so that every card of a
long run, or of several runs side by side, has the same one. Without it the registry is taken as it stands when
the run begins. A run from stored sources uses the commit of the earlier run and takes no other.
--set-aside names the file of the draw of 30 November 2026 with the models that nobody looks at before
the reading instructions are frozen (its lists held_out_heavy and held_out_random). The run fetches
nothing about them: such a model gets no card, and as a base model it is not compared. Without the
option the file of the draw is used if it is there. "--set-aside none" turns the guard off.
A model is listed with the reason in failed.json of the output folder, and the exit code is 1, if it
got no card, if its README could not be read in full, or if a paper that its README names could not
be fetched. In the last two cases the card is written, and the next run tries again.
If the spending limit of the reading model is reached, the run ends there, and the models it has not
built are listed as not built.

instructions prints the page that says what the reading model is told and what code checks afterwards
(schema/reading-instructions-v2.md is this output).
"""
import argparse
import json
import os
import re
import sys
import traceback

from . import card, llm, read, second, sources, web

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SET_ASIDE = os.path.join(os.path.dirname(ROOT), "vault", "model-cards", "reference", "2026-11-30-registry-sample", "held-out", "held_out.json")


def set_aside(path):
    """The ids of the models that are set aside. The file is read by the program and no id of it is printed."""
    if path == "none" or (path is None and not os.path.exists(SET_ASIDE)):
        return set()
    lists = json.load(open(path or SET_ASIDE))
    return {repo_id for name in ("held_out_heavy", "held_out_random") for repo_id in lists[name]}


def main():
    parser = argparse.ArgumentParser(prog="modelcards")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("instructions", help="print what the reading model is told and what code checks afterwards")
    b = commands.add_parser("build", help="build the cards of models on Hugging Face")
    b.add_argument("models", nargs="*", help="repo ids, for example ibm-granite/granite-3.1-8b-instruct")
    b.add_argument("--list", help="a file with one repo id per line")
    b.add_argument("--out", default=os.path.join(ROOT, "cards-v2-dev"))
    b.add_argument("--no-read", action="store_true", help="do not call the reading model")
    b.add_argument("--set-aside", help="the file with the models that are set aside, or none")
    b.add_argument("--stored", help="a folder of cards from an earlier run, whose kept documents are used and nothing else")
    b.add_argument("--stored-replies", action="store_true", help="with --stored: check the replies of that run again and do not ask the reading model")
    b.add_argument("--registry-commit", help="the commit of EvalEval's registry to use (40 characters), instead of the newest one")
    p = commands.add_parser("papers", help="write a second set of cards in which the papers on a card fill what its README left empty")
    p.add_argument("--cards", required=True, help="a folder of cards that build made")
    p.add_argument("--out", required=True, help="a new folder for the second set")
    args = parser.parse_args()
    if args.command == "instructions":
        print(read.instruction_page())
        return
    if args.command == "papers":
        result = second.build(args.cards, args.out)
        print("%d cards written to %s, %d of them with a paper. %d rows in differences.md, %d fields filled from a paper."
              % (len(result["cards"]), args.out, result["with_a_paper"], len(result["rows"]), sum(r["outcome"] == second.FILLED for r in result["rows"])))
        return
    if args.stored_replies and (not args.stored or args.no_read):
        parser.error("--stored-replies goes together with --stored, and not with --no-read")
    if args.stored and os.path.abspath(args.stored) == os.path.abspath(args.out):
        parser.error("--out has to be another folder than --stored, or the stored cards and their replies would be replaced")
    read.QUOTATIONS = False                               # a run reads five fields, and its cards have the fields of the schema file
    models = args.models + ([line.strip() for line in open(args.list) if line.strip()] if args.list else [])
    if args.registry_commit and (args.stored or not re.fullmatch(r"[0-9a-f]{40}", args.registry_commit)):
        parser.error("--registry-commit takes the 40 characters of a commit, and not together with --stored")
    if args.stored:
        run = sources.Stored(args.out, args.stored, set_aside=set_aside(args.set_aside))
        models = models or run.requested
    else:
        run = sources.Run(args.out, set_aside=set_aside(args.set_aside))
        run.registry_commit = args.registry_commit            # None: the registry as it stands (sources.registry)
    if not models:
        parser.error("no model given")
    failed, built = {}, []
    print("%d models are set aside, and nothing about them is fetched" % len(run.set_aside))
    try:
        registry = sources.registry(run)
    except Exception as e:                                # without the registry no id on a card can be resolved
        registry, failed = None, {m: {"reason": "EvalEval's registry could not be read: %s" % e, "card": False} for m in models}
    for repo_id in models if registry else []:
        try:
            done = card.build(repo_id, args.out, run, registry, read=not args.no_read,
                              **({"read_readme": read.from_stored(args.stored)} if args.stored_replies else {}))
            built.append(repo_id)
            if done["incomplete"]:
                failed[repo_id] = {"reason": done["incomplete"], "card": True}
            print("%s: card written to %s%s" % (repo_id, done["folder"], ", INCOMPLETE: " + done["incomplete"] if done["incomplete"] else ""))
            continue
        except llm.SpendingLimit as e:                    # the run ends here
            waiting = [m for m in models if m not in built and m not in failed]
            failed.update({m: {"reason": "not built, because the run stopped: %s" % e, "card": False} for m in waiting})
            print("RUN STOPPED at %s: %s. %d of %d models are listed as not built." % (repo_id, e, len(waiting), len(models)),
                  file=sys.stderr)
            break
        except (sources.NoRecord, sources.SetAside, web.FetchError, card.Invalid) as e:
            failed[repo_id] = {"reason": str(e), "card": False}
        except Exception as e:                            # a fault in the code: shown in full, and the other models still run
            failed[repo_id] = {"reason": "error in the pipeline: %s: %s" % (type(e).__name__, e), "card": False}
            traceback.print_exc()
        print("%s: FAILED, %s" % (repo_id, failed[repo_id]["reason"]), file=sys.stderr)

    path = os.path.join(args.out, "failed.json")              # the list covers earlier runs too, until a model is built again
    listed = json.load(open(path)) if os.path.exists(path) else {}
    listed = {m: e for m, e in listed.items() if m not in models}
    listed.update({m: dict(e, run=run.id) for m, e in failed.items()})
    os.makedirs(args.out, exist_ok=True)
    with open(path, "w") as f:
        json.dump(listed, f, indent=1, ensure_ascii=False)
    print("run %s: %d of %d cards written, %d listed in %s" % (run.id, len(built), len(models), len(failed), path))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
