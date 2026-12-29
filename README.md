<a href="https://hariom312003.github.io/hariom.github.io/">
<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/header-compact.svg">
  <img src="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/header.svg" width="100%" alt="Hariom Gupta. I build AI systems that check their own work. LLM agents, retrieval-augmented generation and computer vision for low light. M.Tech in Data Engineering, IIIT Allahabad.">
</picture>
</a>

<p>
  <a href="https://hariom312003.github.io/hariom.github.io/"><img alt="Portfolio website" src="https://img.shields.io/badge/Portfolio-open_the_website-ffb454?labelColor=0d1326"></a>
  <a href="https://www.linkedin.com/in/hariom-gupta-020195216"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-Hariom_Gupta-0A66C2?labelColor=0d1326"></a>
  <a href="mailto:hariomgupta312003@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-hariomgupta312003%40gmail.com-6c77a0?labelColor=0d1326"></a>
</p>
<!-- LeetCode: add your profile link here, for example <a href="https://leetcode.com/u/YOUR_HANDLE/"><img alt="LeetCode" src="https://img.shields.io/badge/LeetCode-Profile-FFA116?labelColor=0d1326"></a> -->

I build LLM agent and retrieval systems, together with the backends and tests around them, and I do computer vision work on seeing in low light.

**Open to full-time roles in AI/ML, LLM and data engineering.**

## Featured projects

The live demos sleep when idle. If you see a wake-up button, press it and give the app a minute.

### AI SQL Analyst

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/project-sql-compact.svg">
  <img src="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/project-sql.svg" width="100%" alt="A question goes through schema search, SQL writing, validation, execution on PostgreSQL and explanation with a chart. A failed query is repaired up to two times. Example: total revenue by region, East 60,281, North 56,155, South 41,659, West 40,830.">
</picture>

Ask a question about a CSV in plain English. A LangGraph agent writes SQL, validates it before it runs, repairs it if it fails, and answers with an explanation and a chart.

**[Open the live demo](https://aisqlanalyst-p6mhvzfvapyko2ngx9srsp.streamlit.app)** and go to AI Chat, or [read the code](https://github.com/Hariom312003/AI_SQL_Analyst).<br>
`LangGraph` `PostgreSQL` `sqlglot` `ChromaDB` `FastAPI` `Streamlit` `Docker`

An 80-case evaluation harness runs against the real agent and fails CI when it gets worse:

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/evaluation-compact.svg">
  <img src="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/evaluation.svg" width="100%" alt="Evaluation on 80 cases, first run to after fixes: overall 28/80 to 76/80, query accuracy 35.0% to 98.3%, safety cases 3/10 to 9/10, unanswerable 4/10 to 8/10. The fixes followed the first run, so this is not a blind test.">
</picture>

[Method, failures and limits](https://github.com/Hariom312003/AI_SQL_Analyst/tree/main/evals)

### AI Traveller

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/project-travel-compact.svg">
  <img src="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/project-travel.svg" width="100%" alt="Ten-step agent graph: request, memory, retrieval, planner, budget, card rewards, validator, evaluator, save preferences, summary. The validator and evaluator can send a plan back to the planner.">
</picture>

A multi-agent trip planner with hybrid retrieval, a validate-and-replan loop, failover across LLM providers, and refine and rollback of saved plans.

**[Open the live demo](https://agentic-ai-traveller-mnxaqh4vchmkjxdsxkbegz.streamlit.app/)** or [read the code](https://github.com/Hariom312003/Agentic-AI-Traveller).<br>
`LangGraph` `BM25 + vector search` `ChromaDB` `FastAPI` `Streamlit` `SQLite`

### Webpage Q&A Assistant

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/project-web-compact.svg">
  <img src="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/project-web.svg" width="100%" alt="The page is cleaned, chunked, embedded locally and stored in ChromaDB. A question runs through vector and BM25 search, rank fusion merges them and Gemini answers with sources.">
</picture>

A Chrome extension that answers questions about the page you are reading and shows the passages it used.

[Read the code](https://github.com/Hariom312003/webpage-qa-rag-assistant), or see the [earlier version](https://github.com/Hariom312003/webpage-qa-rag) built with LangChain and Ollama.<br>
`Manifest V3` `Hybrid RAG` `Sentence-Transformers` `Gemini` `FastAPI`

### Also

- [Emotion and intent from Hindi or English audio](https://github.com/Hariom312003/audio-emotion-intent-llm), chaining Whisper, NLLB and two classifiers
- Health abnormality detection from PPG signals with Kafka, Spark, HDFS and Cassandra (code not public)

## Experience

**Research Intern, TCS Research and Innovation Labs**, Bengaluru, May to July 2026

- Researched computer vision for autonomous social robots, with a focus on object detection in low light and at night
- Experimented with student-teacher transformer architectures for low-light enhancement and night-to-day image translation, in PyTorch
- Investigated continual open-set domain adaptation and domain-adaptive object detection

**Teaching Assistant**, IIIT Allahabad, for Data Structures and Algorithms and for Machine Learning

## Research and education

### CovHVI, my M.Tech thesis

Noise-covariance-guided low-light image enhancement in the HVI colour space. CovHVI adds a small module to [HVI-CIDNet](https://github.com/Fediory/HVI-CIDNet) (CVPR 2025) that estimates the image’s noise covariance, carries it into the HVI colour space and uses it to suppress noise. The module adds 1,593 parameters.

Trained and tested on LOL-v1 and LOL-v2, measured with PSNR, SSIM and LPIPS. Supervised by Dr. Navjot Singh at IIIT Allahabad. The code is not public.

### Degrees


- **M.Tech, Information Technology (Data Engineering)**, IIIT Allahabad, 2024 to 2026, CGPA 8.09
- **B.Tech, Electronics and Communication**, UIT RGPV, Bhopal, 2020 to 2024, CGPA 7.75
- 350+ problems solved on LeetCode and GeeksforGeeks

## Toolbox

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/stack-compact.svg">
  <img src="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/stack.svg" width="100%" alt="Toolbox from interfaces to data: Streamlit, Chrome extensions, REST APIs; FastAPI, PostgreSQL, sqlglot, SQLite, Docker, GitHub Actions; LangGraph, LangChain, ChromaDB, BM25, rank fusion, LLM evaluation; PyTorch, Transformers, Whisper, NLLB, DistilBERT, Gemini API, Ollama; Python, C++, SQL, pandas, scikit-learn, OpenCV, Spark, Kafka, Cassandra.">
</picture>

<details>
<summary>Toolbox as text</summary>

| Area | Tools |
| --- | --- |
| Languages | Python, C++, SQL |
| Machine learning and vision | PyTorch, Hugging Face Transformers, scikit-learn, NumPy, pandas, OpenCV |
| LLM systems | LangGraph, LangChain, RAG, ChromaDB, Gemini API, Ollama, LLM evaluation |
| Backend and tooling | FastAPI, PostgreSQL, SQLite, Streamlit, Docker, Git, GitHub Actions |
| Data engineering | Spark, Kafka, HDFS, Cassandra |

</details>

## GitHub activity

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/activity-compact.svg">
  <img src="https://raw.githubusercontent.com/Hariom312003/Hariom312003/main/assets/activity.svg" width="100%" alt="GitHub contributions over the last year and the language mix of the featured projects, mostly Python.">
</picture>

---

If you are hiring for AI or data roles, [see the website](https://hariom312003.github.io/hariom.github.io/) or [send me an email](mailto:hariomgupta312003@gmail.com).
