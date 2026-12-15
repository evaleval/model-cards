---
library_name: transformers
license: apache-2.0
base_model: Qwen/Qwen2.5-32B-Instruct
datasets:
- Saxo/ko_cn_translation_tech_social_science_linkbricks_single_dataset
- Saxo/ko_jp_translation_tech_social_science_linkbricks_single_dataset
- Saxo/en_ko_translation_tech_science_linkbricks_single_dataset_with_prompt_text_huggingface
- Saxo/en_ko_translation_social_science_linkbricks_single_dataset_with_prompt_text_huggingface
- Saxo/ko_aspect_sentiment_sns_mall_sentiment_linkbricks_single_dataset_with_prompt_text_huggingface
- Saxo/ko_summarization_linkbricks_single_dataset_with_prompt_text_huggingface
- Saxo/OpenOrca_cleaned_kor_linkbricks_single_dataset_with_prompt_text_huggingface
- Saxo/ko_government_qa_total_linkbricks_single_dataset_with_prompt_text_huggingface_sampled
- Saxo/ko-news-corpus-1
- Saxo/ko-news-corpus-2
- Saxo/ko-news-corpus-3
- Saxo/ko-news-corpus-4
- Saxo/ko-news-corpus-5
- Saxo/ko-news-corpus-6
- Saxo/ko-news-corpus-7
- Saxo/ko-news-corpus-8
- Saxo/ko-news-corpus-9
- maywell/ko_Ultrafeedback_binarized
- youjunhyeok/ko-orca-pair-and-ultrafeedback-dpo
- lilacai/glaive-function-calling-v2-sharegpt
- kuotient/gsm8k-ko
language:
- ko
- en
- jp
- cn
pipeline_tag: text-generation
---

# Model Card for Model ID

<div align="center">
<img src="http://www.linkbricks.com/wp-content/uploads/2024/11/fulllogo.png" />
</div>
<br>
<a href="https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/">Open LLM Leaderboard</a> 🏆 <32B, Rank-2 2025/02/24~
<br>
<br>
<br>

AI専門企業であるLinkbricks Horizon-AI のデータサイエンティストであるジ・ユンソン(Saxo)代表が<br>
Qwen/Qwen2.5-32B-Instructベースモデルを使用し、H100-80G 8個で約35%程度のパラメータをCPT->SFT->DPO->ORPOした多言語強化言語モデル。<br>
8千万件の様々な言語圏のニュースやウィキコーパスを基に、様々なタスク別の日本語・韓国語・中国語・英語クロス学習データと数学や論理判断データを通じて、日中韓英言語のクロスエンハンスメント処理と複雑な論理問題にも対応できるように訓練したモデルである。
-トークナイザーは、単語拡張なしでベースモデルのまま使用します。<br>
-カスタマーレビューやソーシャル投稿の高次元分析及びコーディングとライティング、数学、論理判断などが強化されたモデル。<br>
-Function Call<br>
-Deepspeed Stage=3、rslora及びBAdam Layer Modeを使用 <br>
-「transformers_version」: 「4.46.3」<br>

<br><br>

AI 전문 기업인 Linkbricks Horizon-AI 의 데이터사이언티스트인 지윤성(Saxo) 대표가
Qwen/Qwen2.5-32B-Instruct 베이스모델을 사용해서 H100-80G 8개를 통해 약 35%정도의 파라미터를 CPT->SFT->DPO->ORPO 한 다국어 강화 언어 모델<br>
8천만건의 다양한 언어권의 뉴스 및 위키 코퍼스를 기준으로 다양한 테스크별 일본어-한국어-중국어-영어 교차 학습 데이터와 수학 및 논리판단 데이터를 통하여 한중일영 언어 교차 증강 처리와 복잡한 논리 문제 역시 대응 가능하도록 훈련한 모델이다.<br> 
-토크나이저는 단어 확장 없이 베이스 모델 그대로 사용<br>
-고객 리뷰나 소셜 포스팅 고차원 분석 및 코딩과 작문, 수학, 논리판단 등이 강화된 모델<br>
-Function Call 및 Tool Calling 지원<br>
-Deepspeed Stage=3, rslora 및 BAdam Layer Mode 사용 <br>
-"transformers_version": "4.46.3"<br>
<br><br>

Finetuned by Mr. Yunsung Ji (Saxo), a data scientist and CEO at Linkbricks Horiozn-AI, a company specializing in AI and big data analytics <br>
about 35% of total parameters CPT->SFT->DPO->ORPO training model based on Qwen/Qwen2.5-32B-Instruct through 8 H100-80Gs as multi-lingual boosting language model <br>
It is a model that has been trained to handle Japanese-Korean-Chinese-English cross-training data and 80M  multi-lingual news corpus and logic judgment data for various tasks to enable cross-fertilization processing and complex Korean logic & math problems. <br>
-Tokenizer uses the base model without word expansion<br>
-Models enhanced with high-dimensional analysis of customer reviews and social posts, as well as coding, writing, math and decision making<br>
-Function Calling<br>
-Deepspeed Stage=3, use rslora and BAdam Layer Mode<br>
<br><br>

<a href="www.horizonai.ai">www.horizonai.ai</a>, <a href="www.linkbricks.com">www.linkbricks.com</a>, <a href="www.linkbricks.vc">www.linkbricks.vc</a>
