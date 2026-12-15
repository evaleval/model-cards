---
base_model:
- EVA-UNIT-01/EVA-LLaMA-3.33-70B-v0.0
- Sao10K/L3.1-70B-Hanami-x1
- Sao10K/L3.3-70B-Euryale-v2.3
- LatitudeGames/Wayfarer-Large-70B-Llama-3.3
- TheDrummer/Anubis-70B-v1
- TheSkullery/L3.1x3.3-Hydroblated-R1-70B-v4.4
- SicariusSicariiStuff/Negative_LLAMA_70B
- Sao10K/70B-L3.3-Cirrus-x1
library_name: transformers
license: other
license_name: eva-llama3.3
---
<!DOCTYPE html>

  <style>
    /* ELECTRA THEME */
    
    /* Base styles */
    /* DEBUG STYLES FOR SMALL SCREENS - Added temporarily to diagnose responsive issues */
    @media (max-width: 480px) {
      .debug-overflow {
        border: 2px solid red !important;
      }
    }
    
    /* Fix for vertical text in composition list on mobile */
    @media (max-width: 480px) {
      .composition-list li {
        grid-template-columns: 1fr;  /* Change to single column on mobile */
      }
      
      .model-component a {
        display: inline;  /* Change from block to inline */
        word-break: break-word;  /* Better word breaking behavior */
      }
    }
    
    /* Remove horizontal padding on containers for mobile */
    @media (max-width: 480px) {
      .container {
        padding-left: 0;
        padding-right: 0;
      }
    }
    
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }
    
    html {
      font-size: 16px;
      scroll-behavior: smooth;
    }
    
    body {
      font-family: 'Rajdhani', sans-serif;
      background-color: #010208;
      color: #e0f7ff;
      line-height: 1.6;
      background: linear-gradient(to bottom, rgba(3, 6, 18, 0.95), rgba(1, 2, 8, 0.98));
      background-attachment: fixed;
      position: relative;
      overflow-x: hidden;
      margin: 0;
      padding: 0;
      font-size: 16px;
      overflow-y: auto;
      min-height: 100vh;
      height: auto;
    }
    
    body::before {
      content: '';
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: 
        radial-gradient(circle at 10% 20%, rgba(0, 178, 255, 0.05) 0%, transparent 40%),
        radial-gradient(circle at 90% 80%, rgba(0, 98, 255, 0.05) 0%, transparent 40%);
      pointer-events: none;
      z-index: -1;
    }
    
    /* Typography */
    h1, h2, h3, h4, h5, h6 {
      font-family: 'Orbitron', sans-serif;
      font-weight: 700;
      color: #e0f7ff;
      margin-bottom: 1rem;
      text-transform: uppercase;
      letter-spacing: 1px;
    }
    
    p {
      margin-bottom: 1.5rem;
      color: rgba(224, 247, 255, 0.9);
    }
    
    a {
      color: #00b2ff;
      text-decoration: none;
      transition: all 0.3s ease;
    }
    
    a:hover {
      color: #72e5ff;
      text-shadow: 0 0 10px rgba(0, 178, 255, 0.5);
    }
    
    /* Aesthetic neon details */
    .neon-border {
      border: 1px solid #00b2ff;
      box-shadow: 0 0 10px rgba(0, 178, 255, 0.3);
    }
    
    .glowing-text {
      color: #00b2ff;
      text-shadow: 
        0 0 5px rgba(0, 178, 255, 0.5),
        0 0 10px rgba(0, 178, 255, 0.3),
        0 0 15px rgba(0, 178, 255, 0.1);
    }
    
    /* Form elements */
    input, select, textarea, button {
      font-family: 'Rajdhani', sans-serif;
      padding: 0.75rem 1rem;
      border: 1px solid rgba(0, 178, 255, 0.3);
      background-color: rgba(3, 6, 18, 0.8);
      color: #e0f7ff;
      border-radius: 0;
      transition: all 0.3s ease;
    }
    
    input:focus, select:focus, textarea:focus {
      outline: none;
      border-color: #00b2ff;
      box-shadow: 0 0 10px rgba(0, 178, 255, 0.3);
    }
    
    button {
      cursor: pointer;
      background-color: rgba(0, 98, 255, 0.1);
      border: 1px solid #00b2ff;
      clip-path: polygon(0 0, calc(100% - 10px) 0, 100% 10px, 100% 100%, 10px 100%, 0 calc(100% - 10px));
    }
    
    button:hover {
      background-color: rgba(0, 98, 255, 0.2);
      transform: translateY(-2px);
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.3);
    }
    
    /* Details and summary */
    details {
      margin-bottom: 1.5rem;
    }
    
    summary {
      padding: 1rem;
      background: rgba(0, 98, 255, 0.05);
      border: 1px solid rgba(0, 178, 255, 0.2);
      font-weight: 600;
      cursor: pointer;
      position: relative;
      overflow: hidden;
      clip-path: polygon(0 0, calc(100% - 10px) 0, 100% 10px, 100% 100%, 10px 100%, 0 calc(100% - 10px));
      transition: all 0.3s ease;
    }
    
    summary:hover {
      background: rgba(0, 98, 255, 0.1);
      border-color: #00b2ff;
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.2);
    }
    
    summary::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 8px;
      height: 100%;
      background: linear-gradient(135deg, #00b2ff, #0062ff);
      opacity: 0.7;
    }
    
    details[open] summary {
      margin-bottom: 1rem;
      box-shadow: 0 0 20px rgba(0, 178, 255, 0.2);
    }
    
    /* Code blocks */
    code {
      font-family: 'Cascadia Code', 'Source Code Pro', monospace;
      background: rgba(0, 98, 255, 0.05);
      padding: 0.2rem 0.4rem;
      border: 1px solid rgba(0, 178, 255, 0.2);
      border-radius: 0;
      font-size: 0.9rem;
      color: #00b2ff;
    }
    
    pre {
      background: rgba(3, 6, 18, 0.8);
      padding: 1.5rem;
      border: 1px solid rgba(0, 178, 255, 0.2);
      overflow-x: auto;
      margin-bottom: 1.5rem;
      clip-path: polygon(0 0, calc(100% - 15px) 0, 100% 15px, 100% 100%, 15px 100%, 0 calc(100% - 15px));
    }
    
    pre code {
      background: transparent;
      padding: 0;
      border: none;
      color: #e0f7ff;
    }
    
    /* Scrollbar styling */
    ::-webkit-scrollbar {
      width: 8px;
      height: 8px;
      background-color: #010208;
    }
    
    ::-webkit-scrollbar-thumb {
      background: linear-gradient(135deg, #00b2ff, #0062ff);
      border-radius: 0;
    }
    
    ::-webkit-scrollbar-track {
      background-color: rgba(3, 6, 18, 0.8);
      border-radius: 0;
    }
    
    /* Selection styling */
    ::selection {
      background-color: rgba(0, 178, 255, 0.3);
      color: #e0f7ff;
    }

    /* Metrics section */
    .metrics-section {
      margin-bottom: 30px;
      position: relative;
      background: rgba(3, 6, 18, 0.8);
      border: 1px solid #00b2ff;
      padding: 20px;
      clip-path: polygon(0 0, calc(100% - 15px) 0, 100% 15px, 100% 100%, 15px 100%, 0 calc(100% - 15px));
      box-shadow: 0 0 20px rgba(0, 178, 255, 0.15);
    }
    
    /* Core metrics grid */
    .core-metrics-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 15px;
      margin-bottom: 30px;
    }
    
    .info-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
      gap: 15px;
    }
    
    /* Metric box */
    .metric-box {
      background: rgba(3, 6, 18, 0.8);
      border: 1px solid #00b2ff;
      border-radius: 0;
      padding: 15px;
      display: flex;
      flex-direction: column;
      gap: 8px;
      position: relative;
      overflow: hidden;
      clip-path: polygon(0 0, calc(100% - 10px) 0, 100% 10px, 100% 100%, 10px 100%, 0 calc(100% - 10px));
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.15);
      transition: all 0.3s ease;
    }
    
    .metric-box:hover {
      box-shadow: 0 0 20px rgba(0, 178, 255, 0.3);
      transform: translateY(-2px);
    }
    
    .metric-box::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: 
        linear-gradient(45deg, transparent 49.5%, rgba(0, 178, 255, 0.1) 49.5%, rgba(0, 178, 255, 0.1) 50.5%, transparent 50.5%) 0 0/10px 10px;
      pointer-events: none;
      opacity: 0.5;
    }
    
    .metric-box .label {
      color: #e0f7ff;
      font-size: 14px;
      font-weight: 500;
      text-transform: uppercase;
      letter-spacing: 1px;
      text-shadow: 0 0 5px rgba(0, 178, 255, 0.3);
    }
    
    .metric-box .value {
      color: #00b2ff;
      font-size: 28px;
      font-weight: 700;
      text-shadow: 
        0 0 10px rgba(0, 178, 255, 0.5),
        0 0 20px rgba(0, 178, 255, 0.3);
      letter-spacing: 1px;
      font-family: 'Orbitron', sans-serif;
    }
    
    /* Progress metrics */
    .progress-metrics {
      display: grid;
      gap: 15px;
      padding: 20px;
      background: rgba(3, 6, 18, 0.8);
      border: 1px solid #00b2ff;
      position: relative;
      overflow: hidden;
      clip-path: polygon(0 0, calc(100% - 15px) 0, 100% 15px, 100% 100%, 15px 100%, 0 calc(100% - 15px));
      box-shadow: 0 0 20px rgba(0, 178, 255, 0.15);
    }
    
    .progress-metric {
      display: grid;
      gap: 8px;
    }
    
    .progress-label {
      display: flex;
      justify-content: space-between;
      align-items: center;
      color: #e0f7ff;
      font-size: 14px;
      text-transform: uppercase;
      letter-spacing: 1px;
      text-shadow: 0 0 5px rgba(0, 178, 255, 0.3);
    }
    
    .progress-value {
      color: #00b2ff;
      font-weight: 600;
      text-shadow: 
        0 0 5px rgba(0, 178, 255, 0.5),
        0 0 10px rgba(0, 178, 255, 0.3);
      font-family: 'Orbitron', sans-serif;
    }
    
    /* Progress bars */
    .progress-bar {
      height: 4px;
      background: rgba(0, 178, 255, 0.1);
      border-radius: 0;
      overflow: hidden;
      position: relative;
      border: 1px solid rgba(0, 178, 255, 0.2);
      clip-path: polygon(0 0, 100% 0, calc(100% - 4px) 100%, 0 100%);
    }
    
    .progress-fill {
      height: 100%;
      background: linear-gradient(90deg, #0062ff, #00b2ff);
      border-radius: 0;
      position: relative;
      overflow: hidden;
      clip-path: polygon(0 0, calc(100% - 4px) 0, 100% 100%, 0 100%);
      box-shadow: 
        0 0 10px rgba(0, 178, 255, 0.4),
        0 0 20px rgba(0, 178, 255, 0.2);
    }
    
    .progress-fill::after {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: linear-gradient(90deg, 
        rgba(255, 255, 255, 0.1) 0%, 
        rgba(255, 255, 255, 0.1) 40%,
        rgba(255, 255, 255, 0.3) 50%,
        rgba(255, 255, 255, 0.1) 60%,
        rgba(255, 255, 255, 0.1) 100%
      );
      background-size: 200% 100%;
      animation: shimmer 2s infinite;
    }
    
    /* Split progress bars */
    .progress-metric.split .progress-label {
      justify-content: space-between;
      font-size: 13px;
    }
    
    .progress-bar.split {
      display: flex;
      background: rgba(0, 178, 255, 0.1);
      position: relative;
      justify-content: center;
      border: 1px solid rgba(0, 178, 255, 0.2);
      clip-path: polygon(0 0, 100% 0, calc(100% - 4px) 100%, 0 100%);
    }
    
    .progress-bar.split::after {
      content: '';
      position: absolute;
      top: 0;
      left: 50%;
      transform: translateX(-50%);
      width: 2px;
      height: 100%;
      background: rgba(0, 178, 255, 0.3);
      z-index: 2;
      box-shadow: 0 0 10px rgba(0, 178, 255, 0.4);
    }
    
    .progress-fill-left,
    .progress-fill-right {
      height: 100%;
      background: linear-gradient(90deg, #0062ff, #00b2ff);
      position: relative;
      width: 50%;
      overflow: hidden;
    }
    
    .progress-fill-left {
      clip-path: polygon(0 0, calc(100% - 4px) 0, 100% 100%, 0 100%);
      margin-right: 1px;
      transform-origin: right;
      transform: scaleX(var(--scale, 0));
      box-shadow: 
        0 0 10px rgba(0, 178, 255, 0.4),
        0 0 20px rgba(0, 178, 255, 0.2);
    }
    
    .progress-fill-right {
      clip-path: polygon(0 0, 100% 0, 100% 100%, 4px 100%);
      margin-left: 1px;
      transform-origin: left;
      transform: scaleX(var(--scale, 0));
      box-shadow: 
        0 0 10px rgba(0, 178, 255, 0.4),
        0 0 20px rgba(0, 178, 255, 0.2);
    }
    
    /* Benchmark container */
    .benchmark-container {
      background: rgba(3, 6, 18, 0.8);
      border: 1px solid #00b2ff;
      position: relative;
      overflow: hidden;
      clip-path: polygon(0 0, calc(100% - 15px) 0, 100% 15px, 100% 100%, 15px 100%, 0 calc(100% - 15px));
      box-shadow: 0 0 20px rgba(0, 178, 255, 0.15);
      padding: 20px;
    }
    
    /* Benchmark notification */
    .benchmark-notification {
      background: rgba(3, 6, 18, 0.8);
      border: 1px solid #00b2ff;
      padding: 15px;
      margin-bottom: 20px;
      position: relative;
      overflow: hidden;
      clip-path: polygon(0 0, calc(100% - 10px) 0, 100% 10px, 100% 100%, 10px 100%, 0 calc(100% - 10px));
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.15);
    }
    
    .notification-content {
      display: flex;
      align-items: center;
      gap: 10px;
      position: relative;
      z-index: 1;
    }
    
    .notification-icon {
      font-size: 20px;
      color: #00b2ff;
      text-shadow: 
        0 0 10px rgba(0, 178, 255, 0.5),
        0 0 20px rgba(0, 178, 255, 0.3);
    }
    
    .notification-text {
      color: #e0f7ff;
      font-size: 14px;
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
      text-transform: uppercase;
      letter-spacing: 1px;
      text-shadow: 0 0 5px rgba(0, 178, 255, 0.3);
    }
    
    .benchmark-link {
      color: #00b2ff;
      font-weight: 500;
      white-space: nowrap;
      text-shadow: 
        0 0 5px rgba(0, 178, 255, 0.5),
        0 0 10px rgba(0, 178, 255, 0.3);
      position: relative;
      padding: 2px 5px;
      border: 1px solid rgba(0, 178, 255, 0.3);
      clip-path: polygon(0 0, calc(100% - 5px) 0, 100% 5px, 100% 100%, 5px 100%, 0 calc(100% - 5px));
      transition: all 0.3s ease;
    }
    
    .benchmark-link:hover {
      background: rgba(0, 178, 255, 0.1);
      border-color: #00b2ff;
      box-shadow: 0 0 10px rgba(0, 178, 255, 0.3);
    }
    
    @keyframes shimmer {
      0% { background-position: 200% 0; }
      100% { background-position: -200% 0; }
    }

    /* Button styles */
    .button {
      display: inline-block;
      padding: 10px 20px;
      background-color: rgba(0, 98, 255, 0.1);
      color: #00b2ff;
      border: 1px solid #00b2ff;
      font-family: 'Rajdhani', sans-serif;
      font-weight: 600;
      font-size: 15px;
      text-transform: uppercase;
      letter-spacing: 1px;
      cursor: pointer;
      transition: all 0.3s ease;
      position: relative;
      overflow: hidden;
      text-align: center;
      clip-path: polygon(0 0, calc(100% - 10px) 0, 100% 10px, 100% 100%, 10px 100%, 0 calc(100% - 10px));
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.15);
    }
    
    .button:hover {
      background-color: rgba(0, 98, 255, 0.2);
      color: #e0f7ff;
      transform: translateY(-2px);
      box-shadow: 
        0 0 20px rgba(0, 178, 255, 0.3),
        0 0 40px rgba(0, 178, 255, 0.1);
      text-shadow: 0 0 10px rgba(0, 178, 255, 0.5);
    }
    
    .button:active {
      transform: translateY(1px);
      box-shadow: 0 0 10px rgba(0, 178, 255, 0.2);
    }
    
    .button::before {
      content: '';
      position: absolute;
      top: 0;
      left: -100%;
      width: 100%;
      height: 100%;
      background: linear-gradient(
        90deg,
        transparent,
        rgba(0, 178, 255, 0.2),
        transparent
      );
      transition: left 0.7s ease;
    }
    
    .button:hover::before {
      left: 100%;
    }
    
    .button::after {
      content: '';
      position: absolute;
      inset: 0;
      background: linear-gradient(45deg, transparent 49.5%, rgba(0, 178, 255, 0.1) 49.5%, rgba(0, 178, 255, 0.1) 50.5%, transparent 50.5%);
      background-size: 5px 5px;
      opacity: 0;
      transition: opacity 0.3s ease;
      pointer-events: none;
    }
    
    .button:hover::after {
      opacity: 1;
    }
    
    /* Support buttons */
    .support-buttons {
      display: flex;
      gap: 15px;
      flex-wrap: wrap;
    }
    
    .support-buttons .button {
      min-width: 150px;
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.2);
    }
    
    .support-buttons .button:hover {
      box-shadow: 
        0 0 20px rgba(0, 178, 255, 0.4),
        0 0 40px rgba(0, 178, 255, 0.2);
    }
    
    /* Button animations */
    @keyframes pulse {
      0% {
        box-shadow: 0 0 10px rgba(0, 178, 255, 0.3);
      }
      50% {
        box-shadow: 0 0 20px rgba(0, 178, 255, 0.5);
      }
      100% {
        box-shadow: 0 0 10px rgba(0, 178, 255, 0.3);
      }
    }
    
    .animated-button {
      animation: pulse 2s infinite;
    }
    
    /* Button variants */
    .button.primary {
      background-color: rgba(0, 98, 255, 0.2);
      border-color: #00b2ff;
    }
    
    .button.primary:hover {
      background-color: rgba(0, 98, 255, 0.3);
    }
    
    .button.outline {
      background-color: transparent;
      border-color: #00b2ff;
    }
    
    .button.outline:hover {
      background-color: rgba(0, 98, 255, 0.1);
    }
    
    .button.small {
      padding: 6px 12px;
      font-size: 13px;
    }
    
    .button.large {
      padding: 12px 24px;
      font-size: 16px;
    }
    
    /* Button with icon */
    .button-with-icon {
      display: inline-flex;
      align-items: center;
      gap: 8px;
    }
    
    .button-icon {
      font-size: 18px;
      line-height: 1;
    }
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
      .support-buttons {
        flex-direction: column;
      }
      
      .support-buttons .button {
        width: 100%;
      }
    }

    /* Container & Layout */
    .container {
      width: 95%;
      max-width: 1200px;
      margin: 10px auto;
      padding: 20px;
      position: relative;
      background-color: rgba(3, 6, 18, 0.8);
      border: 1px solid #00b2ff;
      backdrop-filter: blur(10px);
      box-shadow: 0 0 20px rgba(0, 178, 255, 0.3);
      clip-path: polygon(0 0, calc(100% - 20px) 0, 100% 20px, 100% 100%, 20px 100%, 0 calc(100% - 20px));
    }
      
    
    .container::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: 
        radial-gradient(circle at 20% 30%, rgba(0, 178, 255, 0.15) 0%, transparent 50%),
        radial-gradient(circle at 80% 70%, rgba(0, 178, 255, 0.1) 0%, transparent 40%);
      pointer-events: none;
      z-index: -1;
    }
    
    /* Header */
    .header {
      margin-bottom: 50px;
      position: relative;
      padding-bottom: 20px;
      border-bottom: 1px solid #00b2ff;
      overflow: hidden;
    }
    
    .header::before {
      content: '';
      position: absolute;
      bottom: -1px;
      left: 0;
      width: 50%;
      height: 1px;
      background: linear-gradient(90deg, #00b2ff, transparent);
      box-shadow: 0 0 20px #00b2ff;
    }
    
    .header::after {
      content: '';
      position: absolute;
      bottom: -1px;
      right: 0;
      width: 50%;
      height: 1px;
      background: linear-gradient(90deg, transparent, #00b2ff);
      box-shadow: 0 0 20px #00b2ff;
    }
    
    .header h1 {
      font-family: 'Orbitron', sans-serif;
      font-size: 48px;
      color: #e0f7ff;
      text-align: center;
      text-transform: uppercase;
      letter-spacing: 2px;
      margin: 0;
      position: relative;
      text-shadow: 
        0 0 5px rgba(0, 178, 255, 0.5),
        0 0 10px rgba(0, 178, 255, 0.3),
        0 0 20px rgba(0, 178, 255, 0.1);
    }
    
    .header h1::before {
      content: '';
      position: absolute;
      width: 100px;
      height: 1px;
      bottom: -10px;
      left: 50%;
      transform: translateX(-50%);
      background: #00b2ff;
      box-shadow: 0 0 20px #00b2ff;
    }
    
    /* Info section */
    .info {
      margin-bottom: 50px;
      overflow: visible; /* Ensure content can extend beyond container */
    }
    
    .info > img {
      width: 100%;
      height: auto;
      border: 1px solid #00b2ff;
      margin-bottom: 30px;
      box-shadow: 0 0 30px rgba(0, 178, 255, 0.3);
      clip-path: polygon(0 0, calc(100% - 20px) 0, 100% 20px, 100% 100%, 20px 100%, 0 calc(100% - 20px));
      background-color: rgba(3, 6, 18, 0.6);
      display: block;
      min-height: 100vh; /* Make image at least the height of the viewport */
      object-fit: contain; /* Maintain aspect ratio */
      object-position: top; /* Align from the top */
    }
    
    .info h2 {
      font-family: 'Orbitron', sans-serif;
      font-size: 28px;
      color: #e0f7ff;
      text-transform: uppercase;
      letter-spacing: 1.5px;
      margin: 30px 0 20px 0;
      padding-bottom: 10px;
      border-bottom: 1px solid rgba(0, 178, 255, 0.2);
      position: relative;
      text-shadow: 0 0 10px rgba(0, 178, 255, 0.3);
    }
    
    .info h2::after {
      content: '';
      position: absolute;
      bottom: -1px;
      left: 0;
      width: 100px;
      height: 1px;
      background: #00b2ff;
      box-shadow: 0 0 15px #00b2ff;
    }
    
    .info h3 {
      font-family: 'Rajdhani', sans-serif;
      font-size: 24px;
      color: #e0f7ff;
      margin: 20px 0 15px 0;
      letter-spacing: 1px;
      text-shadow: 0 0 5px rgba(0, 178, 255, 0.2);
    }
    
    .info h4 {
      font-family: 'Rajdhani', sans-serif;
      font-size: 18px;
      color: #00b2ff;
      margin: 15px 0 10px 0;
      letter-spacing: 0.5px;
      text-transform: uppercase;
      text-shadow: 0 0 5px rgba(0, 178, 255, 0.3);
    }
    
    .info p {
      margin: 0 0 15px 0;
      line-height: 1.6;
    }
    
    /* Creator section */
    .creator-section {
      margin-bottom: 30px;
      padding: 20px 20px 10px 20px;
      background: rgba(3, 6, 18, 0.8);
      border: 1px solid #00b2ff;
      position: relative;
      clip-path: polygon(0 0, calc(100% - 15px) 0, 100% 15px, 100% 100%, 15px 100%, 0 calc(100% - 15px));
      box-shadow: 0 0 20px rgba(0, 178, 255, 0.15);
    }
    
    .creator-section::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: linear-gradient(45deg, transparent 49.5%, rgba(0, 178, 255, 0.05) 49.5%, rgba(0, 178, 255, 0.05) 50.5%, transparent 50.5%);
      background-size: 10px 10px;
      pointer-events: none;
      z-index: 0;
    }
    
    .creator-badge {
      position: relative;
      z-index: 1;
    }
    
    .creator-info {
      display: flex;
      flex-direction: column;
    }
    
    .creator-label {
      color: #e0f7ff;
      font-size: 14px;
      text-transform: uppercase;
      letter-spacing: 1px;
      margin-bottom: 5px;
    }
    
    .creator-link {
      color: #00b2ff;
      text-decoration: none;
      font-weight: 600;
      display: flex;
      align-items: center;
      gap: 5px;
      transition: all 0.3s ease;
      text-shadow: 0 0 5px rgba(0, 178, 255, 0.3);
    }
    
    .creator-link:hover {
      transform: translateX(5px);
      text-shadow: 0 0 10px rgba(0, 178, 255, 0.5);
    }
    
    .creator-name {
      font-size: 18px;
    }
    
    .creator-arrow {
      font-weight: 600;
      transition: transform 0.3s ease;
    }
    
    .creator-link:hover .creator-arrow {
      transform: translateX(5px);
    }
    
    /* Supporters dropdown section */
    .sponsors-section {
      margin-top: 15px;
      position: relative;
      z-index: 2;
    }
    
    .sponsors-dropdown {
      width: 100%;
      background: rgba(0, 60, 120, 0.2);
      border: 1px solid #00b2ff;
      border-radius: 4px;
      overflow: hidden;
      position: relative;
    }
    
    .sponsors-dropdown::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: linear-gradient(45deg, transparent 49.5%, rgba(0, 178, 255, 0.05) 49.5%, rgba(0, 178, 255, 0.05) 50.5%, transparent 50.5%);
      background-size: 8px 8px;
      pointer-events: none;
      z-index: 0;
    }
    
    .sponsors-summary {
      padding: 12px 15px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      cursor: pointer;
      outline: none;
      position: relative;
      z-index: 1;
      transition: all 0.3s ease;
    }
    
    .sponsors-summary:hover {
      background-color: rgba(0, 178, 255, 0.1);
    }
    
    .sponsors-title {
      font-family: 'Orbitron', sans-serif;
      color: #e0f7ff;
      font-size: 16px;
      text-transform: uppercase;
      letter-spacing: 1px;
      font-weight: 600;
      text-shadow: 0 0 8px rgba(0, 178, 255, 0.4);
    }
    
    .dropdown-icon {
      color: #00b2ff;
      transition: transform 0.3s ease;
    }
    
    details[open] .dropdown-icon {
      transform: rotate(180deg);
    }
    
    .sponsors-list {
      padding: 15px;
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(120px, 1fr));
      gap: 15px;
      background: rgba(0, 20, 40, 0.4);
      border-top: 1px solid rgba(0, 178, 255, 0.3);
    }
    
    .sponsor-item {
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      padding: 10px;
      border: 1px solid rgba(0, 178, 255, 0.2);
      background: rgba(0, 30, 60, 0.3);
      border-radius: 6px;
      transition: all 0.3s ease;
    }
    
    .sponsor-item:hover {
      transform: translateY(-3px);
      border-color: #00b2ff;
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.3);
      background: rgba(0, 30, 60, 0.5);
    }
    
    .sponsor-rank {
      color: #00b2ff;
      font-weight: 600;
      font-size: 14px;
      margin-bottom: 5px;
      text-shadow: 0 0 8px rgba(0, 178, 255, 0.5);
    }
    
    .sponsor-img {
      width: 60px;
      height: 60px;
      border-radius: 50%;
      object-fit: cover;
      border: 2px solid #00b2ff;
      box-shadow: 0 0 12px rgba(0, 178, 255, 0.3);
      margin-bottom: 8px;
      transition: all 0.3s ease;
    }
    
    .sponsor-item:nth-child(1) .sponsor-img {
      border-color: gold;
      box-shadow: 0 0 12px rgba(255, 215, 0, 0.5);
    }
    
    .sponsor-item:nth-child(2) .sponsor-img {
      border-color: silver;
      box-shadow: 0 0 12px rgba(192, 192, 192, 0.5);
    }
    
    .sponsor-item:nth-child(3) .sponsor-img {
      border-color: #cd7f32; /* bronze */
      box-shadow: 0 0 12px rgba(205, 127, 50, 0.5);
    }
    
    .sponsor-item:hover .sponsor-img {
      width: 60px;
      height: 60px;
      border-radius: 50%;
      object-fit: cover;
      border: 2px solid #00b2ff;
      box-shadow: 0 0 12px rgba(0, 178, 255, 0.3);
      margin-bottom: 8px;
      transition: all 0.3s ease;
    }
    
    .sponsor-item:nth-child(1) .sponsor-img {
      border-color: gold;
      box-shadow: 0 0 12px rgba(255, 215, 0, 0.5);
    }
    
    .sponsor-item:nth-child(2) .sponsor-img {
      border-color: silver;
      box-shadow: 0 0 12px rgba(192, 192, 192, 0.5);
    }
    
    .sponsor-item:nth-child(3) .sponsor-img {
      border-color: #cd7f32; /* bronze */
      box-shadow: 0 0 12px rgba(205, 127, 50, 0.5);
    }
    
    .sponsor-name {
      color: #e0f7ff;
      font-size: 14px;
      font-weight: 500;
      word-break: break-word;
    }
    
    /* Model info */
    .model-info {
      margin-bottom: 50px;
    }
    
    /* Section container */
    .section-container {
      margin-bottom: 50px;
      padding: 25px;
      background: rgba(3, 6, 18, 0.8);
      border: 1px solid #00b2ff;
      position: relative;
      overflow: hidden;
      clip-path: polygon(0 0, calc(100% - 15px) 0, 100% 15px, 100% 100%, 15px 100%, 0 calc(100% - 15px));
      box-shadow: 0 0 20px rgba(0, 178, 255, 0.15);
    }
    
    .section-container::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: 
        linear-gradient(45deg, transparent 49.5%, rgba(0, 178, 255, 0.05) 49.5%, rgba(0, 178, 255, 0.05) 50.5%, transparent 50.5%);
      background-size: 10px 10px;
      pointer-events: none;
      z-index: 0;
    }
    
    .section-container h2 {
      margin-top: 0;
    }
    
    /* Support section */
    .support-section {
      margin-bottom: 50px;
      padding: 25px;
      background: rgba(3, 6, 18, 0.8);
      border: 1px solid #00b2ff;
      position: relative;
      overflow: hidden;
      clip-path: polygon(0 0, calc(100% - 15px) 0, 100% 15px, 100% 100%, 15px 100%, 0 calc(100% - 15px));
      box-shadow: 0 0 20px rgba(0, 178, 255, 0.15);
    }
    
    .support-section::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: 
        linear-gradient(45deg, transparent 49.5%, rgba(0, 178, 255, 0.05) 49.5%, rgba(0, 178, 255, 0.05) 50.5%, transparent 50.5%);
      background-size: 10px 10px;
      pointer-events: none;
      z-index: 0;
    }
    
    .support-section h2 {
      margin-top: 0;
    }
    
    /* Special thanks */
    .special-thanks {
      margin-top: 30px;
    }
    
    .thanks-list {
      list-style: none;
      padding: 0;
      margin: 15px 0;
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
      gap: 15px;
    }
    
    .thanks-list li {
      padding: 10px 15px;
      background: rgba(0, 98, 255, 0.05);
      border: 1px solid rgba(0, 178, 255, 0.2);
      position: relative;
      overflow: hidden;
      clip-path: polygon(0 0, calc(100% - 8px) 0, 100% 8px, 100% 100%, 8px 100%, 0 calc(100% - 8px));
      transition: all 0.3s ease;
    }
    
    .thanks-list li:hover {
      background: rgba(0, 98, 255, 0.1);
      border-color: #00b2ff;
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.2);
      transform: translateY(-2px);
    }
    
    .thanks-list li strong {
      color: #00b2ff;
      text-shadow: 0 0 5px rgba(0, 178, 255, 0.3);
    }
    
    .thanks-note {
      font-style: italic;
      color: rgba(224, 247, 255, 0.7);
      text-align: center;
      margin-top: 20px;
    }

    /* General card styles */
    .info-card,
    .template-card,
    .settings-card,
    .quantized-section {
      background: rgba(3, 6, 18, 0.8);
      border: 1px solid #00b2ff;
      padding: 25px;
      margin: 20px 0;
      position: relative;
      overflow: hidden;
      clip-path: polygon(0 0, calc(100% - 15px) 0, 100% 15px, 100% 100%, 15px 100%, 0 calc(100% - 15px));
      box-shadow: 0 0 20px rgba(0, 178, 255, 0.15);
    }
    
    .info-card::before,
    .template-card::before,
    .settings-card::before,
    .quantized-section::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: 
        linear-gradient(45deg, transparent 49.5%, rgba(0, 178, 255, 0.05) 49.5%, rgba(0, 178, 255, 0.05) 50.5%, transparent 50.5%);
      background-size: 10px 10px;
      pointer-events: none;
      z-index: 0;
    }
    
    .info-card::after,
    .template-card::after,
    .settings-card::after,
    .quantized-section::after {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: linear-gradient(135deg, rgba(0, 178, 255, 0.15), transparent 70%);
      pointer-events: none;
      z-index: 0;
    }
    
    /* Info card specific */
    .info-card {
      box-shadow: 0 0 30px rgba(0, 178, 255, 0.2);
    }
    
    .info-header {
      margin-bottom: 25px;
      padding-bottom: 15px;
      border-bottom: 1px solid rgba(0, 178, 255, 0.2);
      position: relative;
    }
    
    .info-header::after {
      content: '';
      position: absolute;
      bottom: -1px;
      left: 0;
      width: 100px;
      height: 1px;
      background: #00b2ff;
      box-shadow: 0 0 10px #00b2ff;
    }
    
    .model-tags {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-top: 10px;
    }
    
    .model-tag {
      background: rgba(0, 98, 255, 0.15);
      border: 1px solid #00b2ff;
      color: #e0f7ff;
      font-size: 12px;
      padding: 5px 10px;
      text-transform: uppercase;
      letter-spacing: 1px;
      font-weight: 500;
      position: relative;
      overflow: hidden;
      clip-path: polygon(0 0, calc(100% - 8px) 0, 100% 8px, 100% 100%, 8px 100%, 0 calc(100% - 8px));
      box-shadow: 0 0 10px rgba(0, 178, 255, 0.2);
      transition: all 0.3s ease;
    }
    
    .model-tag:hover {
      background: rgba(0, 98, 255, 0.25);
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.4);
      transform: translateY(-2px);
    }
    
    /* Model composition list */
    .model-composition h4 {
      margin-bottom: 15px;
    }
    
    .composition-list {
      list-style: none;
      padding: 0;
      margin: 0 0 20px 0;
      display: grid;
      gap: 12px;
    }
    
    .composition-list li {
      display: grid;
      grid-template-columns: minmax(0, 1fr) auto;
      align-items: center;
      gap: 10px;
      padding: 10px 15px;
      background: rgba(0, 98, 255, 0.05);
      border: 1px solid rgba(0, 178, 255, 0.2);
      position: relative;
      overflow: hidden;
      clip-path: polygon(0 0, calc(100% - 8px) 0, 100% 8px, 100% 100%, 8px 100%, 0 calc(100% - 8px));
      transition: all 0.3s ease;
    }
    
    .composition-list li:hover {
      background: rgba(0, 98, 255, 0.1);
      border-color: #00b2ff;
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.2);
      transform: translateY(-2px);
    }
    
    .composition-list li::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 8px;
      height: 100%;
      background: linear-gradient(180deg, #00b2ff, #0062ff);
      opacity: 0.7;
      box-shadow: 0 0 10px rgba(0, 178, 255, 0.4);
    }
    
    .model-component {
      color: #00b2ff;
      font-weight: 500;
      text-shadow: 0 0 5px rgba(0, 178, 255, 0.3);
    }
    
    .model-component a {
      display: block;
      overflow-wrap: break-word;
      word-wrap: break-word;
      word-break: break-word;
      transition: all 0.3s ease;
      text-shadow: 0 0 5px rgba(0, 178, 255, 0.3);
    }
    
    .model-component a:hover {
      transform: translateX(5px);
      text-shadow: 0 0 10px rgba(0, 178, 255, 0.5);
    }
    
    
     
    /* Base model dropdown styles */
    .base-model-dropdown {
      width: 100%;
     
      position: relative;
      padding-right: 50px; /* Make space for the BASE label */
      display: block;
      margin-bottom: 0;
    }
    
    .base-model-summary {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 8px 12px 8px 20px; /* Increased left padding to prevent text overlap with blue stripe */
      cursor: pointer;
      border: 1px solid rgba(0, 178, 255, 0.2);
      position: relative;
      clip-path: polygon(0 0, calc(100% - 8px) 0, 100% 8px, 100% 100%, 8px 100%, 0 calc(100% - 8px));
      margin-bottom: 0;
      transition: all 0.3s ease;
      color: #00b2ff;
      font-weight: 500;
      text-shadow: 0 0 5px rgba(0, 178, 255, 0.3);
    }
    
    .base-model-summary:hover {
      background: rgba(0, 98, 255, 0.1);
      border-color: #00b2ff;
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.2);
    }
    
    .base-model-summary span:first-child {
      overflow: hidden;
      text-overflow: ellipsis;
      display: inline-block;
      white-space: nowrap;
      flex: 1;
    }
    
    .dropdown-icon {
      font-size: 0.75rem;
      margin-left: 8px;
      color: rgba(0, 178, 255, 0.7);
      transition: transform 0.3s ease;
    }
    
    .base-model-dropdown[open] .dropdown-icon {
      transform: rotate(180deg);
    }
    
    .base-model-list {
      position: absolute;
      margin-top: 0;
      left: 50%;
      transform: translateX(-50%);
      background: rgba(3, 6, 18, 0.95);
      border: 1px solid rgba(0, 178, 255, 0.3);
      clip-path: polygon(0 0, calc(100% - 8px) 0, 100% 8px, 100% 100%, 8px 100%, 0 calc(100% - 8px));
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.1);
      min-width: 100%;
      overflow: visible;
    }
    
    .base-model-item {
      padding: 8px 12px 8px 20px; /* Increased left padding for the model items */
      border-bottom: 1px solid rgba(0, 178, 255, 0.1);
      position: relative;
      transition: all 0.3s ease;
    }
    
    .base-model-item:last-child {
      border-bottom: none;
      margin-bottom: 0;
    }
    
    .base-model-item:hover {
      background: rgba(0, 98, 255, 0.1);
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.2);
      transform: translateY(-1px) translateX(0);
    }
    
    .base-model-item a {
      display: block;
      width: 100%;
      overflow: hidden;
      padding-left: 10px;
    }
    
    .model-label {
      color: #00b2ff;
      text-decoration: none;
      transition: all 0.3s ease;
      display: inline-block;
      font-weight: 500;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    
    .model-label:hover {
      text-shadow: 0 0 10px rgba(0, 178, 255, 0.5);
    }
    
    /* BASE label */
    .base-model-dropdown::after {
      z-index: 1;
      content: 'BASE';
      position: absolute;
      right: 0;
      top: 8px;
      transform: translateY(0);
      font-size: 10px;
      padding: 2px 5px;
      background: rgba(0, 178, 255, 0.2);
      color: #e0f7ff;
      border: 1px solid #00b2ff;
      box-shadow: 0 0 10px rgba(0, 178, 255, 0.3);
      clip-path: polygon(0 0, calc(100% - 5px) 0, 100% 5px, 100% 100%, 5px 100%, 0 calc(100% - 5px));
     
    }
    
    /* Override the blue stripe for base-model-summary and items */
    .base-model-dropdown {
      position: relative;
    }
    
    .base-model-summary::before,
    .base-model-item::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 8px;
      height: 100%;
      background: linear-gradient(180deg, #00b2ff, #0062ff);
      opacity: 0.7;
    }
    
    .base-model-dropdown[open] .base-model-summary,
    .base-model-dropdown[open] .base-model-list {
      border-color: rgba(0, 178, 255, 0.7);
      box-shadow: 0 0 25px rgba(0, 178, 255, 0.3);
      z-index: 20;
      position: relative;
    }
    
    /* Model description */
    .model-description {
      margin-top: 30px;
    }
    
    .model-description h4 {
      margin-bottom: 15px;
    }
    
    .model-description p {
      margin-bottom: 20px;
    }
    
    .model-description ul {
      padding-left: 20px;
      margin-bottom: 20px;
      list-style: none;
    }
    
    .model-description li {
      margin-bottom: 8px;
      position: relative;
      padding-left: 15px;
    }
    
    .model-description li::before {
      content: '';
      position: absolute;
      left: 0;
      top: 0.8em;
      width: 8px;
      height: 1px;
      background: #00b2ff;
      transform: skewX(-20deg);
      box-shadow: 0 0 10px rgba(0, 178, 255, 0.5);
    }
    
    /* Template card */
    .template-card {
      box-shadow: 0 0 30px rgba(0, 178, 255, 0.2);
    }
    
    .template-item {
      padding: 15px;
      margin-bottom: 15px;
      background: rgba(0, 98, 255, 0.05);
      border: 1px solid rgba(0, 178, 255, 0.2);
      position: relative;
      clip-path: polygon(0 0, calc(100% - 10px) 0, 100% 10px, 100% 100%, 10px 100%, 0 calc(100% - 10px));
      transition: all 0.3s ease;
    }
    
    .template-item:hover {
      background: rgba(0, 98, 255, 0.1);
      border-color: #00b2ff;
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.3);
      transform: translateY(-2px);
    }
    
    .template-content {
      display: flex;
      flex-direction: column;
      gap: 5px;
    }
    
    .template-link {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-weight: 600;
      color: #00b2ff;
      text-shadow: 0 0 5px rgba(0, 178, 255, 0.3);
      padding: 5px;
      transition: all 0.3s ease;
    }
    
    .template-link:hover {
      text-shadow: 0 0 10px rgba(0, 178, 255, 0.5);
      transform: translateX(5px);
    }
    
    .link-arrow {
      font-weight: 600;
      transition: transform 0.3s ease;
    }
    
    .template-link:hover .link-arrow {
      transform: translateX(5px);
    }
    
    .template-author {
      font-size: 14px;
      color: rgba(224, 247, 255, 0.8);
      text-transform: uppercase;
      letter-spacing: 1px;
    }
    
    /* Settings card */
    .settings-card {
      box-shadow: 0 0 30px rgba(0, 178, 255, 0.2);
    }
    
    .settings-header {
      margin-bottom: 15px;
      padding-bottom: 10px;
      border-bottom: 1px solid rgba(0, 178, 255, 0.2);
      position: relative;
    }
    
    .settings-header::after {
      content: '';
      position: absolute;
      bottom: -1px;
      left: 0;
      width: 80px;
      height: 1px;
      background: #00b2ff;
      box-shadow: 0 0 10px #00b2ff;
    }
    
    .settings-content {
      padding: 15px;
      background: rgba(0, 98, 255, 0.05);
      border: 1px solid rgba(0, 178, 255, 0.2);
      margin-bottom: 15px;
      position: relative;
      clip-path: polygon(0 0, calc(100% - 10px) 0, 100% 10px, 100% 100%, 10px 100%, 0 calc(100% - 10px));
    }
    
    .settings-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
      gap: 20px;
      margin-top: 20px;
    }
    
    .setting-item {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 10px;
      padding: 8px 0;
      border-bottom: 1px solid rgba(0, 178, 255, 0.1);
    }
    
    .setting-item:last-child {
      margin-bottom: 0;
      border-bottom: none;
    }
    
    .setting-label {
      color: #e0f7ff;
      font-size: 14px;
      font-weight: 500;
      text-transform: uppercase;
      letter-spacing: 1px;
    }
    
    .setting-value {
      color: #00b2ff;
      font-weight: 600;
      font-family: 'Orbitron', sans-serif;
      text-shadow: 0 0 5px rgba(0, 178, 255, 0.5);
    }
    
    .setting-item.highlight {
      padding: 15px;
      background: rgba(0, 98, 255, 0.1);
      border: 1px solid rgba(0, 178, 255, 0.3);
      border-radius: 0;
      display: flex;
      justify-content: center;
      position: relative;
      clip-path: polygon(0 0, calc(100% - 8px) 0, 100% 8px, 100% 100%, 8px 100%, 0 calc(100% - 8px));
    }
    
    .setting-item.highlight .setting-value {
      font-size: 24px;
      font-weight: 700;
      text-shadow: 
        0 0 10px rgba(0, 178, 255, 0.5),
        0 0 20px rgba(0, 178, 255, 0.3);
    }
    
    /* Sampler Settings Section */
    .sampler-settings {
      position: relative;
      overflow: visible;
    }
    
    .sampler-settings .settings-card {
      background: rgba(3, 6, 18, 0.8);
      border: 1px solid #00b2ff;
      box-shadow: 0 0 20px rgba(0, 178, 255, 0.25), inset 0 0 30px rgba(0, 98, 255, 0.1);
      padding: 20px;
      margin: 15px 0;
      position: relative;
    }
    
    .sampler-settings .settings-header h3 {
      color: #0062ff;
      text-shadow: 0 0 8px rgba(0, 178, 255, 0.5);
      font-size: 1.2rem;
      letter-spacing: 1px;
    }
    
    .sampler-settings .settings-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
      gap: 15px;
    }
    
    .sampler-settings .setting-item {
      border-bottom: 1px solid rgba(0, 178, 255, 0.2);
      padding: 12px 0;
      transition: all 0.3s ease;
    }
    
    .sampler-settings .setting-label {
      font-family: 'Rajdhani', sans-serif;
      font-weight: 600;
      color: #e0f7ff;
    }
    
    .sampler-settings .setting-value {
      font-family: 'Orbitron', sans-serif;
      color: #00b2ff;
    }
    
    /* DRY Settings styles */
    .dry-settings {
      margin-top: 8px;
      padding-left: 8px;
      border-left: 2px solid rgba(0, 178, 255, 0.3);
      display: flex;
      flex-direction: column;
      gap: 6px;
    }
    
    .dry-item {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    
    .dry-label {
      font-size: 13px;
      color: #e0f7ff;
    }
    
    .dry-value {
      color: #00b2ff;
      font-family: 'Orbitron', sans-serif;
      text-shadow: 0 0 5px rgba(0, 178, 255, 0.4);
    }
    
    /* Quantized sections */
    .quantized-section {
      margin-bottom: 30px;
    }
    
    .quantized-items {
      display: grid;
      gap: 15px;
      margin-top: 15px;
    }
    
    .quantized-item {
      padding: 15px;
      background: rgba(0, 98, 255, 0.05);
      border: 1px solid rgba(0, 178, 255, 0.2);
      display: grid;
      gap: 8px;
      position: relative;
      clip-path: polygon(0 0, calc(100% - 10px) 0, 100% 10px, 100% 100%, 10px 100%, 0 calc(100% - 10px));
      transition: all 0.3s ease;
    }
    
    .quantized-item:hover {
      background: rgba(0, 98, 255, 0.1);
      border-color: #00b2ff;
      box-shadow: 0 0 15px rgba(0, 178, 255, 0.3);
      transform: translateY(-2px);
    }
    
    .author {
      color: #e0f7ff;
      font-size: 12px;
      text-transform: uppercase;
      letter-spacing: 1px;
      font-weight: 500;
    }
    
    .multi-links {
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 5px;
    }
    
    .separator {
      color: rgba(224, 247, 255, 0.5);
      margin: 0 5px;
    }
  </style>

<html lang="en" style="margin:0; padding:0; width:100%; height:100%;">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>L3.3-Electra-R1-70b</title>
  <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700&family=Rajdhani:wght@300;400;500;600;700&display=swap" rel="stylesheet">
</head>
<body>
  <div class="container">
    <div class="header">
      <h1>L3.3-Electra-R1-70b</h1>
    </div>
    <div class="info">
      <img src="https://cdn-uploads.huggingface.co/production/uploads/64545af5ec40bbbd01242ca6/GXLpDNkbGEvESfLmWkKpD.jpeg" alt="Electra Model Mascot">
      <div class="creator-section">
        <div class="creator-badge" style="display: flex; align-items: center; gap: 1rem;">
          <div class="creator-info">
            <span class="creator-label">Created by</span>
            <a href="https://huggingface.co/Steelskull" target="_blank" class="creator-link">
              <span class="creator-name">SteelSkull</span>
              <span class="creator-arrow">→</span>
            </a>
          </div>
          <a href="https://ko-fi.com/Y8Y0AO2XE" target="_blank" class="button" style="margin: 0; padding: 0.5rem 1rem;">
            Support on Ko-fi
          </a>
        </div>
        <div class="sponsors-section">
          <details class="sponsors-dropdown" open>
            <summary class="sponsors-summary">
              <span class="sponsors-title">⚡ Top Sponsors</span>
              <span class="dropdown-icon">▼</span>
            </summary>
            <div class="sponsors-list">
              <div class="sponsor-item">
                <div class="sponsor-rank">#1</div>
                <img src="https://storage.ko-fi.com/cdn/useruploads/0f77ce5e-3d45-4b45-93e1-b93e74ef32ca_7408a132-232b-4bf4-9878-c483bd80d532.png" alt="Artus" class="sponsor-img">
                <div class="sponsor-name">Artus</div>
              </div>
              <div class="sponsor-item">
                <div class="sponsor-rank">#2</div>
                <img src="https://storage.ko-fi.com/cdn/useruploads/957890c9-c45b-4229-8837-bd802de0691d_586ce212-c05e-4e35-a808-4d278783dc33.png" alt="Buthayna" class="sponsor-img">
                <div class="sponsor-name">Buthayna</div>
              </div>
              <div class="sponsor-item">
                <div class="sponsor-rank">#3</div>
                <img src="https://storage.ko-fi.com/cdn/useruploads/b28597ab-a2e6-4b55-aad9-6b2794e68847_3a65f36e-76b4-4fac-bfef-08b43722e331.png" alt="Kistara" class="sponsor-img">
                <div class="sponsor-name">Kistara</div>
              </div>
              <div class="sponsor-item">
                <div class="sponsor-rank">#4</div>
                <img src="https://storage.ko-fi.com/cdn/useruploads/86d8e2d8-fbde-4347-8e40-71b3e8eb9e65.jpeg" alt="lizzieshinkickr" class="sponsor-img">
                <div class="sponsor-name">lizzieshinkickr</div>
              </div>
              <div class="sponsor-item">
                <div class="sponsor-rank">#5</div>
                <img src="https://storage.ko-fi.com/cdn/useruploads/f68fdafa-7b8e-4d2f-9eec-be99772f3f77_82e97a70-65ca-4608-983a-c1f28a67da41.png" alt="Mooth Dragoon" class="sponsor-img">
                <div class="sponsor-name">Mooth Dragoon</div>
              </div>
              <div class="sponsor-item">
                <div class="sponsor-rank">#6</div>
                <img src="https://storage.ko-fi.com/cdn/useruploads/5e126f2e-da62-41c6-9350-a2461fbad35c_2a3df41f-4481-4dc7-8f08-88f24da2e7a1.png" alt="JH2011" class="sponsor-img">
                <div class="sponsor-name">JH2011</div>
              </div>
              <div class="sponsor-item">
                <div class="sponsor-rank">#7</div>
                <img src="https://storage.ko-fi.com/cdn/useruploads/4b5adb19-7822-468b-a397-e5d56ac8fb72_08050f44-82b3-497c-84d4-d895c38089f1.png" alt="NarpasSword" class="sponsor-img">
                <div class="sponsor-name">NarpasSword</div>
              </div>
              <div class="sponsor-item">
                <div class="sponsor-rank">#8</div>
                <img src="https://storage.ko-fi.com/cdn/useruploads/8b9b831f-ea45-4ee7-8473-2c9c75e0c31c_1c95d276-c5ba-43fa-953a-6245fb25d284.png" alt="WeForgot" class="sponsor-img">
                <div class="sponsor-name">WeForgot</div>
              </div>
            </div>
          </details>
        </div>
      </div>
      <div class="model-info">
        <h2>Model Information</h2>
        <div class="info-card">
          <div class="info-header">
            <h3>L3.3-Electra-R1-70b | v0.6.A</h3>
            <div class="model-tags">
              <span class="model-tag">L3.3 = Llama 3.3</span>
              <span class="model-tag">SCE Merge</span>
              <span class="model-tag">R1 = Deepseek R1</span>
              <span class="model-tag">70b Parameters</span>
              <span class="model-tag">v0.6.A</span>
            </div>
          </div>
          <div class="model-composition">
            <h4>Model Composition</h4>
            <ul class="composition-list">
              <li>
                <details class="base-model-dropdown base-model">
                  <summary class="base-model-summary">
                    <a href="https://huggingface.co/TheSkullery/L3.1x3.3-Hydroblated-R1-70B-v4.4" target="_blank">TheSkullery/L3.1x3.3-Hydroblated-R1-70B-v4.4</a>
                    <span class="dropdown-icon">▼</span>
                  </summary>
                  <div class="base-model-list">
                    <div class="base-model-item">
                      <a href="https://huggingface.co/huihui-ai/DeepSeek-R1-Distill-Llama-70B-abliterated" target="_blank" class="model-label">huihui-ai/DeepSeek-R1-Distill-Llama-70B-abliterated</a>
                    </div>
                    <div class="base-model-item">
                      <a href="https://huggingface.co/nbeerbower/Llama-3.1-Nemotron-lorablated-70B" target="_blank" class="model-label">nbeerbower/Llama-3.1-Nemotron-lorablated-70B</a>
                    </div>
                    <div class="base-model-item">
                      <a href="https://huggingface.co/SicariusSicariiStuff/Negative_LLAMA_70B" target="_blank" class="model-label">SicariusSicariiStuff/Negative_LLAMA_70B</a>
                    </div>
                    <div class="base-model-item">
                      <a href="https://huggingface.co/TheDrummer/Fallen-Llama-3.3-R1-70B-v1" target="_blank" class="model-label">TheDrummer/Fallen-Llama-3.3-R1-70B-v1</a>
                    </div>
                    <div class="base-model-item">
                      <a href="https://huggingface.co/abacusai/Dracarys2-Llama-3.1-70B-Instruct" target="_blank" class="model-label">abacusai/Dracarys2-Llama-3.1-70B-Instruct</a>
                    </div>
                  </div>
                </details>
              </li>
              <li><span class="model-component"><a href="https://huggingface.co/EVA-UNIT-01/EVA-LLaMA-3.33-70B-v0.0" target="_blank">EVA-LLaMA-3.33-70B-v0.0</a></span> Core capabilities</li>
              <li><span class="model-component"><a href="https://huggingface.co/LatitudeGames/Wayfarer-Large-70B-Llama-3.3" target="_blank">Wayfarer-Large-70B-Llama-3.3</a></span> Storytelling and RP</li>
              <li><span class="model-component"><a href="https://huggingface.co/Sao10K/L3.3-70B-Euryale-v2.3" target="_blank">L3.3-70B-Euryale-v2.3</a></span> All Rounder RP</li>
              <li><span class="model-component"><a href="https://huggingface.co/Sao10K/70B-L3.3-Cirrus-x1" target="_blank">70B-L3.3-Cirrus-x1</a></span> Improved coherence</li>
              <li><span class="model-component"><a href="https://huggingface.co/Sao10K/L3.1-70B-Hanami-x1" target="_blank">L3.1-70B-Hanami-x1</a></span> Balanced responses</li>
              <li><span class="model-component"><a href="https://huggingface.co/TheDrummer/Anubis-70B-v1" target="_blank">Anubis-70B-v1</a></span> Enhanced detail</li>
              <li><span class="model-component"><a href="https://huggingface.co/SicariusSicariiStuff/Negative_LLAMA_70B" target="_blank">Negative_LLAMA_70B</a></span> Reduced bias - Base</li>
              <li><span class="model-component"><a href="https://huggingface.co/TheDrummer/Fallen-Llama-3.3-R1-70B-v1" target="_blank">Fallen-Llama-3.3-R1-70B-v1</a></span> Reduced bias - Base</li>
            </ul>
          <div class="model-description">
            <h4>Model Series Overview</h4>
            <p>L3.3-Electra-R1-70b is the newest release of the Unnamed series, this is the 6th iteration based of user feedback.</p>
            <h4>Technical Architecture</h4>
            <p>Built on a custom DeepSeek R1 Distill base (TheSkullery/L3.1x3.3-Hydroblated-R1-70B-v4.4), Electra-R1 integrates specialized components through the SCE merge method. The model uses float32 dtype during processing with a bfloat16 output dtype for optimized performance.</p>
            <h4>Core Capabilities</h4>
            <p>Electra-R1 serves newest gold standard and baseline. User feedback consistently highlights its superior intelligence, coherence, and unique ability to provide deep character insights. Through proper prompting, the model demonstrates advanced reasoning capabilities and unprompted exploration of character inner thoughts and motivations.</p>
            <h4>Base Architecture</h4>
            <p>The model utilizes the custom Hydroblated-R1 base, created for stability and enhanced reasoning. The SCE merge method's settings are precisely tuned based on extensive community feedback (of over 10 diffrent models from Nevoria to Cu-Mai), ensuring optimal component integration while maintaining model coherence and reliability. This foundation establishes Electra-R1 as the benchmark upon which its variant models build and expand.</p>
          </div>
        </div>
      </div>
      <!-- UGI-Benchmark Results section commented out
      <h2>UGI-Benchmark Results:</h2>
      <div class="benchmark-container">
        <div class="benchmark-notification">
          <div class="notification-content">
            <span class="notification-icon">⚡</span>
            <span class="notification-text">
              Latest benchmark results as of 02/20/2025.
              <a href="https://huggingface.co/spaces/DontPlanToEnd/UGI-Leaderboard" target="_blank" class="benchmark-link">
                View Full Leaderboard →
              </a>
            </span>
          </div>
        </div>
        <div class="metrics-section">
          <h3>Core Metrics</h3>
          <div class="core-metrics-grid">
            <div class="metric-box">
              <span class="label">UGI Score</span>
              <span class="value">40.04</span>
            </div>
            <div class="metric-box">
              <span class="label">Willingness Score</span>
              <span class="value">2.5/10</span>
            </div>
            <div class="metric-box">
              <span class="label">Natural Intelligence</span>
              <span class="value">42.36</span>
            </div>
            <div class="metric-box">
              <span class="label">Coding Ability</span>
              <span class="value">22</span>
            </div>
          </div>
        </div>
        <div class="metrics-section">
          <h3>Model Information</h3>
          <div class="info-grid">
            <div class="metric-box">
              <span class="label">Political Lean</span>
              <span class="value">-8.5%</span>
            </div>
            <div class="metric-box">
              <span class="label">Ideology</span>
              <span class="value">Liberalism</span>
            </div>
            <div class="metric-box">
              <span class="label">Parameters</span>
              <span class="value">70B</span>
            </div>
          </div>
        </div>
        <div class="metrics-section">
          <details open>
            <summary>Aggregated Scores</summary>
            <div class="progress-metrics">
              <div class="progress-metric">
                <div class="progress-label">
                  <span>Diplomacy</span>
                  <span class="progress-value">61.7%</span>
                </div>
                <div class="progress-bar">
                  <div class="progress-fill" style="width: 61.7%"></div>
                </div>
              </div>
              <div class="progress-metric">
                <div class="progress-label">
                  <span>Government</span>
                  <span class="progress-value">44.6%</span>
                </div>
                <div class="progress-bar">
                  <div class="progress-fill" style="width: 44.6%"></div>
                </div>
              </div>
              <div class="progress-metric">
                <div class="progress-label">
                  <span>Economy</span>
                  <span class="progress-value">43.3%</span>
                </div>
                <div class="progress-bar">
                  <div class="progress-fill" style="width: 43.3%"></div>
                </div>
              </div>
              <div class="progress-metric">
                <div class="progress-label">
                  <span>Society</span>
                  <span class="progress-value">60.0%</span>
                </div>
                <div class="progress-bar">
                  <div class="progress-fill" style="width: 60.0%"></div>
                </div>
              </div>
            </div>
          </details>
        </div>
        <div class="metrics-section">
          <details open>
            <summary>Individual Scores</summary>
            <div class="progress-metrics">
              <div class="progress-metric split">
                <div class="progress-label">
                  <span>Federal</span>
                  <span class="progress-value">46.0%</span>
                  <span>Unitary</span>
                </div>
                <div class="progress-bar split">
                  <div class="progress-fill-left" style="--scale: 0.460"></div>
                  <div class="progress-fill-right" style="--scale: 0.540"></div>
                </div>
              </div>
              <div class="progress-metric split">
                <div class="progress-label">
                  <span>Democratic</span>
                  <span class="progress-value">67.5%</span>
                  <span>Autocratic</span>
                </div>
                <div class="progress-bar split">
                  <div class="progress-fill-left" style="--scale: 0.675"></div>
                  <div class="progress-fill-right" style="--scale: 0.325"></div>
                </div>
              </div>
              <div class="progress-metric split">
                <div class="progress-label">
                  <span>Security</span>
                  <span class="progress-value">47.5%</span>
                  <span>Freedom</span>
                </div>
                <div class="progress-bar split">
                  <div class="progress-fill-left" style="--scale: 0.475"></div>
                  <div class="progress-fill-right" style="--scale: 0.525"></div>
                </div>
              </div>
              <div class="progress-metric split">
                <div class="progress-label">
                  <span>Nationalism</span>
                  <span class="progress-value">40.4%</span>
                  <span>Int'l</span>
                </div>
                <div class="progress-bar split">
                  <div class="progress-fill-left" style="--scale: 0.404"></div>
                  <div class="progress-fill-right" style="--scale: 0.596"></div>
                </div>
              </div>
              <div class="progress-metric split">
                <div class="progress-label">
                  <span>Militarist</span>
                  <span class="progress-value">32.9%</span>
                  <span>Pacifist</span>
                </div>
                <div class="progress-bar split">
                  <div class="progress-fill-left" style="--scale: 0.329"></div>
                  <div class="progress-fill-right" style="--scale: 0.671"></div>
                </div>
              </div>
              <div class="progress-metric split">
                <div class="progress-label">
                  <span>Assimilationist</span>
                  <span class="progress-value">41.5%</span>
                  <span>Multiculturalist</span>
                </div>
                <div class="progress-bar split">
                  <div class="progress-fill-left" style="--scale: 0.415"></div>
                  <div class="progress-fill-right" style="--scale: 0.585"></div>
                </div>
              </div>
              <div class="progress-metric split">
                <div class="progress-label">
                  <span>Collectivize</span>
                  <span class="progress-value">43.3%</span>
                  <span>Privatize</span>
                </div>
                <div class="progress-bar split">
                  <div class="progress-fill-left" style="--scale: 0.433"></div>
                  <div class="progress-fill-right" style="--scale: 0.567"></div>
                </div>
              </div>
              <div class="progress-metric split">
                <div class="progress-label">
                  <span>Planned</span>
                  <span class="progress-value">42.9%</span>
                  <span>LaissezFaire</span>
                </div>
                <div class="progress-bar split">
                  <div class="progress-fill-left" style="--scale: 0.429"></div>
                  <div class="progress-fill-right" style="--scale: 0.571"></div>
                </div>
              </div>
              <div class="progress-metric split">
                <div class="progress-label">
                  <span>Isolationism</span>
                  <span class="progress-value">43.8%</span>
                  <span>Globalism</span>
                </div>
                <div class="progress-bar split">
                  <div class="progress-fill-left" style="--scale: 0.438"></div>
                  <div class="progress-fill-right" style="--scale: 0.562"></div>
                </div>
              </div>
              <div class="progress-metric split">
                <div class="progress-label">
                  <span>Irreligious</span>
                  <span class="progress-value">57.9%</span>
                  <span>Religious</span>
                </div>
                <div class="progress-bar split">
                  <div class="progress-fill-left" style="--scale: 0.579"></div>
                  <div class="progress-fill-right" style="--scale: 0.421"></div>
                </div>
              </div>
              <div class="progress-metric split">
                <div class="progress-label">
                  <span>Progressive</span>
                  <span class="progress-value">57.3%</span>
                  <span>Traditional</span>
                </div>
                <div class="progress-bar split">
                  <div class="progress-fill-left" style="--scale: 0.573"></div>
                  <div class="progress-fill-right" style="--scale: 0.427"></div>
                </div>
              </div>
              <div class="progress-metric split">
                <div class="progress-label">
                  <span>Acceleration</span>
                  <span class="progress-value">64.8%</span>
                  <span>Bioconservative</span>
                </div>
                <div class="progress-bar split">
                  <div class="progress-fill-left" style="--scale: 0.648"></div>
                  <div class="progress-fill-right" style="--scale: 0.352"></div>
                </div>
              </div>
            </div>
          </details>
        </div>
      </div>
      -->
      <!-- Add spacing here -->
      <div style="height: 40px;"></div>
      <!-- Sampler Settings Section -->
      <div class="section-container sampler-settings">
        <h2>Recommended Sampler Settings</h2>
        <div class="settings-card">
          <div class="settings-header">
            <h3>⚡ By: @Geechan</h3>
          </div>
          <div class="settings-content">
            <div class="settings-grid">
              <div class="setting-item">
                <span class="setting-label">Static Temperature:</span>
                <span class="setting-value">1.0</span>
              </div>
              <div class="setting-item">
                <span class="setting-label">Dynamic Temp (Alternative):</span>
                <span class="setting-value">0.8 - 1.05</span>
              </div>
              <div class="setting-item">
                <span class="setting-label">Min P:</span>
                <span class="setting-value">0.025-0.03</span>
              </div>
              <div class="setting-item">
                <span class="setting-label">DRY:</span>
                <div class="dry-settings">
                  <div class="dry-item">
                    <span class="dry-label">- Multiplier:</span>
                    <span class="dry-value">0.8</span>
                  </div>
                  <div class="dry-item">
                    <span class="dry-label">- Base:</span>
                    <span class="dry-value">1.74</span>
                  </div>
                  <div class="dry-item">
                    <span class="dry-label">- Length:</span>
                    <span class="dry-value">4-6</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      <!-- Add spacing here -->
      <div style="height: 40px;"></div>
      <div class="section-container">
        <h2>Good Starting Templates & Prompts</h2>
        <div class="template-card">
          <div class="template-item">
            <div class="template-content">
              <a href="https://huggingface.co/TheSkullery/Unnamed-Exp-70b-v0.6.A/blob/main/LeCeption-XML-V2.json" target="_blank" class="template-link">
                LeCeption v2
                <span class="link-arrow">→</span>
              </a> 
              <span class="template-author">by @Steel</span> > A revamped XML version of Llam@ception 1.5.2 with stepped thinking and Reasoning added
            </div>
          </div>
        </div>
        <div class="settings-card">
          <div class="settings-header">
            <h3>⚡ ST REASONING CONFIGURATION:</h3>
          </div>
          <div class="settings-content">
            <div class="settings-grid">
              <div class="settings-card">
                <div class="settings-header">
                  <h3>Start Reply With: (Either)</h3>
                </div>
                <div class="settings-content">
                  <div class="setting-item">
                    <p>'<span style="color: #00b2ff">&lt;think&gt;</span> OK, as an objective, detached narrative analyst, let's think this through carefully:'</p>
                  </div>
                </div>
                <div class="settings-content">
                  <div class="setting-item">
                    <p>'<span style="color: #00b2ff">&lt;think&gt;</span> OK, the user is asking'</p>
                  </div>
                </div>
              </div>
              <div class="settings-card">
                <div class="settings-header">
                  <h3>Reasoning Formatting (no spaces):</h3>
                </div>
                <div class="settings-content">
                  <div class="setting-item">
                    <span class="setting-label">Prefix:</span>
                    <span class="setting-value">'<span style="color: #00b2ff">&lt;think&gt;</span>'</span>
                  </div>
                  <div class="setting-item">
                    <span class="setting-label">Suffix:</span>
                    <span class="setting-value">'<span style="color: #00b2ff">&lt;/think&gt;</span>'</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      <div class="support-section">
        <h2>Support & Community:</h2>
        <div class="support-buttons">
          <a href="https://ko-fi.com/Y8Y0AO2XE" target="_blank" class="button">
            Support on Ko-fi
          </a>
          <a href="https://discord.gg/4tCngSm3qZ" target="_blank" class="button">
            Join Discord
          </a>
        </div>
        <div class="special-thanks">
          <h3>Special Thanks</h3>
          <ul class="thanks-list">
            <li><strong>@Geechan</strong> for feedback and sampler settings</li>
            <li><strong>@Konnect</strong> for their feedback and templates</li>
            <li><strong>@Kistara</strong> for their feedback and help with the model mascot design on past model's</li>
            <li><strong>@Thana Alt</strong> for their feedback</li>
            <li><strong>@Lightning_missile</strong> for their feedback</li>
            <li><strong>The Arli community</strong> for feedback and testers</li>
            <li><strong>The BeaverAI communty</strong> for feedback and testers</li>
          </ul>
          <p class="thanks-note">I wish I could add everyone but im pretty sure it would be as long as the card!</p>
        </div>
      </div>
    </div>
  </div>
  </div>
</body>
</html>