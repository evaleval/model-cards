---
base_model:
- DoppelReflEx/MN-12B-Mimicore-WhiteSnake
- LatitudeGames/Wayfarer-12B
library_name: transformers
tags:
- mergekit
- merge
license: cc-by-nc-4.0
---
<style>
  @import url('https://fonts.googleapis.com/css2?family=Playwrite+CA+Guides&display=swap');
  @import url('https://fonts.googleapis.com/css2?family=Lato:wght@400;700&display=swap');
  .lato-regular {
    font-family: "Lato", sans-serif;
    font-weight: 400;
    font-style: normal;
  }
  .lato-bold {
    font-family: "Lato", sans-serif;
    font-weight: 700;
    font-style: normal;
  }
  .playwrite-ca-guides-regular {
    font-family: "Playwrite CA Guides", cursive !important;
    font-weight: 400;
    font-style: normal;
  }
  body {
    margin:0;
    padding:0;
    font-size: 16px;
  }
  .main-container {
    background-color: #ebf3ff;
    border: 1px solid #466db9;
    border-radius: 8px;
    color: #050315;
    margin:16px;
    padding:16px;
    font-size: 16px;
    width: 95%;
  }
  h1, h2, h3 {
    color: #050315;
    margin-top: 16px;
  }
  .soft-blue-custom {
    color: #466db9 !important;
  }
  .alink {
    font-weight:400;
    text-decoration:none;
  }
  .main-banner-image {
    max-width:100%;
    border-radius:8px;
    align-self:center;
    justify-self: center;
    border: 1px solid #466db9;
    margin: 8px 16px
  }
  pre.code-block, pre {
    font-size: clamp(10px, 1.3vw, 14px);
    white-space: pre; 
    margin: 1em 0;
    background-color: #1a1a1a;
    padding: 1em;
    border-radius: 4px;
    color: #a9a6de;
    overflow-x: auto;
  }
  p {
    font-weight:500;
  }
  .pb {
    padding-bottom: 8px;
  }
  .mb {
    margin-bottom: 8px;
  }
  .bold {
    font-weight: 600;
  }
  .secondary {
    color: #a9a6de;
  }
  .accent {
    color: #403bb7;
  }
  .tac {
    text-align:center;
  }
  .border-custom-dot {
    border: 1px dashed #466db9;
    border-radius: 16px;
    padding:0 8px;
  }
  .border-custom {
    border: 1px solid #466db9;
    border-radius: 8px;
    padding:0 8px;
  }
  .as {
    padding-left: 16px;
  }
  .as2 {
    padding-left: 24px;
  }
</style>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link href="https://fonts.googleapis.com/css2?family=Playwrite+CA+Guides&display=swap" rel="stylesheet">
</head>
<body>
  <div class="main-container">  
    <div class="playwrite-ca-guides-regular pb tac">
      <h1 class="soft-blue-custom">Mimicore-Nocture-12B</h1>
      <h2 class="soft-blue-custom">12B - <a href="https://huggingface.co/DoppelReflEx/MiniusLight-24B" class="accent bold">24B-v1</a> - <a href="https://huggingface.co/DoppelReflEx/MiniusLight-24B-v1.01" class="accent bold">24B-v1.01</a></h2>
      <img src="https://cdn.donmai.us/original/c9/92/__shorekeeper_wuthering_waves_drawn_by_tracyton__c9927708eb4f9284e7d137f48f1bf3b5.jpg" alt="cover image" class="main-banner-image"/>
      <a href="https://twitter.com/Kana_bgyjs/status/1841842990257778971" class="alink soft-blue-custom">Origin Content (Click Here)</a>  
    </div>
    <div class="info lato-regular">
      <div class="border-custom-dot mb">    
        <h2 class="soft-blue-custom">What is this?</h2>
        <div class="as">
          <p>
            A nice, simple Slerp merge of my model, <a class="alink soft-blue-custom bold" href="https://huggingface.co/DoppelReflEx/MN-12B-Mimicore-WhiteSnake">DoppelReflEx/MN-12B-Mimicore-WhiteSnake</a>
            <span class="secondary">&</span>
            <a class="alink soft-blue-custom bold" href="https://huggingface.co/LatitudeGames/Wayfarer-12B">LatitudeGames/Wayfarer-12B</a>.
          </p>
          <p>Its eval score is a bit lower compare to origin model, Mimicore-WhiteSnake. But in return have a strong advantage in Roleplay with text adventure format (3rd perspective as 'You'). It's also good at normal 3rd perspective and 1st perpective.</p>
          <p>Overall, nice to try model, if you want to try.</p>
        </div>
      </div>
      <div class="border-custom-dot mb">
        <h2 class="soft-blue-custom">GGUF</h2>
        <h3 class="accent"><a href="https://huggingface.co/mradermacher/MN-12B-Mimicore-Nocturne-GGUF" class="accent bold">Static</a> - <a class="accent bold" href="https://huggingface.co/mradermacher/MN-12B-Mimicore-Nocturne-i1-GGUF">iMatrix</a></h3>
      </div>
      <div class="border-custom-dot">  
        <h2 class="soft-blue-custom">Other information</h2>
        <div class="as">
          <h3><span class="soft-blue-custom">Chat Template? </span>ChatML<span class="soft-blue-custom">, of course!</span></h3>
          <h3 class="soft-blue-custom">Merge Method<h3/>
            <details class="border-custom">
              <summary class="soft-blue-custom">Detail YAML Config</summary>
              <pre>
  {
  models:
    - model: DoppelReflEx/MN-12B-Mimicore-WhiteSnake
    - model: LatitudeGames/Wayfarer-12B
  merge_method: slerp
  base_model: DoppelReflEx/MN-12B-Mimicore-WhiteSnake
  parameters:
    t: [0.1, 0.3, 0.6, 0.3, 0.1]
  dtype: bfloat16
  }
              </pre>
            </detail>
        </div>
      </div>
    </div>
  </div>
</body>