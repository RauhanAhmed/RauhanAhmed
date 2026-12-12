<div align="center">

<a href="https://rauhanahmed.in">
  <img src="./assets/hero.svg" width="100%" alt="Rauhan Ahmed Siddiqui — AI Systems Engineer. Official LangChain ecosystem contributor. Building AI systems that solve real business problems, not just demos." />
</a>

<p>
  <a href="https://rauhanahmed.in"><img src="./assets/connect-website.svg" height="40" alt="Website — rauhanahmed.in" /></a>
  &nbsp;
  <a href="https://www.linkedin.com/in/rauhan-ahmed/"><img src="./assets/connect-linkedin.svg" height="40" alt="LinkedIn — Rauhan Ahmed" /></a>
  &nbsp;
  <a href="https://huggingface.co/Rauhan"><img src="./assets/connect-huggingface.svg" height="40" alt="Hugging Face — Rauhan" /></a>
  &nbsp;
  <a href="mailto:rauhaan.siddiqui@gmail.com"><img src="./assets/connect-email.svg" height="40" alt="Email — Get in touch" /></a>
</p>

<a href="https://github.com/RauhanAhmed">
  <img src="./assets/telemetry.svg" width="100%" alt="Live engineering telemetry: public commits this year, GitHub stars, 7,000+ PyPI downloads, and a number one global AI competition rank." />
</a>

</div>

<h2 align="center"><samp>&gt;_ FLAGSHIP_OPEN_SOURCE</samp></h2>

<div align="center">

<p>
  <a href="https://github.com/RauhanAhmed/langchain-dynamic-tools-middleware"><img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub repository" /></a>
  &nbsp;
  <a href="https://pypi.org/project/langchain-dynamic-tools-middleware"><img src="https://img.shields.io/badge/PyPI-langchain--dynamic--tools--middleware-3775A9?style=for-the-badge&amp;logo=pypi&amp;logoColor=white" alt="PyPI package" /></a>
  &nbsp;
  <img src="https://img.shields.io/badge/LangChain-Official_Ecosystem-1C3C3C?style=for-the-badge&amp;logo=langchain&amp;logoColor=white" alt="Official LangChain ecosystem" />
</p>

<h3>langchain-dynamic-tools-middleware</h3>

<p><b>Official LangChain Ecosystem package · local Rust-accelerated hybrid retrieval for dynamic tool selection</b></p>

</div>

> **Give your agent 100 tools. Pay for 4. Keep every point of accuracy.**
>
> An open-source middleware for LangChain agents that retrieves only the most relevant tools for each request — using local hybrid search instead of another LLM call. Recognized and listed in the official **LangChain Ecosystem**.

<a href="https://github.com/RauhanAhmed/langchain-dynamic-tools-middleware">
  <img src="./assets/benchmark.svg" width="100%" alt="Benchmark with 100 tools: 80.5% fewer prompt tokens, 108ms selection latency and 122x faster than LangChain's LLM tool selector, 0% accuracy loss at 69.7% BFCL versus 69.3% baseline, and $0 additional API cost." />
</a>

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <sub><b>THE PROBLEM</b></sub>
      <p>As agents move from demos to production, tool inventories grow to dozens or hundreds of APIs, databases, CRMs, and internal systems. Sending every tool schema on every turn inflates token costs, adds latency, and causes tool confusion.</p>
    </td>
    <td width="50%" valign="top">
      <sub><b>THE SOLUTION</b></sub>
      <p>Local hybrid retrieval over tool definitions using Alibaba's Rust-based <code>zvec</code> engine. No extra model calls, no additional API cost, and no accuracy trade-off.</p>
    </td>
  </tr>
</table>

- **Dense embeddings — `MiniLM`:** semantic intent matching across diverse agent workflows.
- **Sparse embeddings — `SPLADE`:** exact matching for specialized tool names, database schemas, and parameters.
- **Fusion — `Reciprocal Rank Fusion (RRF)`:** fuses both signals into a high-precision shortlist with zero model calls.
- **Result:** the agent sees only the **4 most relevant tools out of 100** while scoring `69.7% BFCL` vs a `69.3%` baseline.

<p align="center">
  <a href="https://github.com/RauhanAhmed/langchain-dynamic-tools-middleware"><b>Explore the repository&nbsp;→</b></a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://pypi.org/project/langchain-dynamic-tools-middleware"><b>Install from PyPI&nbsp;→</b></a>
</p>

<h2 align="center"><samp>&gt;_ FEATURED_SYSTEMS</samp></h2>

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <sub><samp>01 · GENERATIVE AI / COMPUTER VISION</samp></sub>
      <h3><a href="https://github.com/RauhanAhmed/GemFit">GemFit</a></h3>
      <p>AI virtual jewelry and fashion try-on platform combining diffusion inpainting with facial and hand keypoint tracking, OpenCV spatial alignment, and memory optimization for photorealistic real-time fitting.</p>
      <sub>REAL-TIME FITTING · DIFFUSION INPAINTING · SPATIAL ALIGNMENT</sub>
      <p>
        <img src="https://img.shields.io/badge/Diffusers-FF9900?style=flat-square" alt="Diffusers" />
        <img src="https://img.shields.io/badge/Stable_Diffusion_2-000000?style=flat-square" alt="Stable Diffusion 2" />
        <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&amp;logo=opencv&amp;logoColor=white" alt="OpenCV" />
        <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&amp;logo=docker&amp;logoColor=white" alt="Docker" />
      </p>
    </td>
    <td width="50%" valign="top">
      <sub><samp>02 · MULTI-AGENT / QUANTITATIVE FINANCE</samp></sub>
      <h3><a href="https://github.com/RauhanAhmed">Autonomous Financial Intelligence Analyst</a></h3>
      <p>Autonomous multi-modal financial agent using Google Gemini and Agno orchestration to ingest live market feeds, run natural-language analytical queries, and generate investment dossiers.</p>
      <sub>LIVE MARKET DATA · NL ANALYTICS · INVESTMENT DOSSIERS</sub>
      <p>
        <img src="https://img.shields.io/badge/Google_Gemini-4285F4?style=flat-square&amp;logo=google&amp;logoColor=white" alt="Google Gemini" />
        <img src="https://img.shields.io/badge/Agno-Multi--Agent-000000?style=flat-square" alt="Agno Multi-Agent" />
        <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&amp;logo=streamlit&amp;logoColor=white" alt="Streamlit" />
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <sub><samp>03 · COMPUTER VISION / GANS</samp></sub>
      <h3><a href="https://github.com/RauhanAhmed/HyperRez">HyperRez</a></h3>
      <p>Open-source super-resolution library delivering image enhancement and facial feature restoration in three lines of code — published on PyPI with <b>7,000+ global downloads</b>.</p>
      <sub>THREE-LINE API · FACE RESTORATION · PUBLISHED PACKAGE</sub>
      <p>
        <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&amp;logo=pytorch&amp;logoColor=white" alt="PyTorch" />
        <img src="https://img.shields.io/badge/RealESRGAN-FF5A1F?style=flat-square" alt="RealESRGAN" />
        <img src="https://img.shields.io/badge/GFPGAN-10B981?style=flat-square" alt="GFPGAN" />
        <img src="https://img.shields.io/badge/7k%2B-Downloads-3775A9?style=flat-square&amp;logo=pypi&amp;logoColor=white" alt="7,000+ downloads" />
      </p>
    </td>
    <td width="50%" valign="top">
      <sub><samp>04 · AGENTIC ORCHESTRATION / MULTIMODAL</samp></sub>
      <h3><a href="https://github.com/RauhanAhmed/ConversAI">ConversAI</a></h3>
      <p>End-to-end conversational agent framework managing multi-source extraction from PDFs, video feeds, and web URLs through semantic reasoning to automated action dispatch.</p>
      <sub>MULTIMODAL INGESTION · SEMANTIC REASONING · ACTION DISPATCH</sub>
      <p>
        <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&amp;logo=langchain&amp;logoColor=white" alt="LangChain" />
        <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&amp;logo=fastapi&amp;logoColor=white" alt="FastAPI" />
        <img src="https://img.shields.io/badge/Groq_Inference-F04D23?style=flat-square" alt="Groq Inference" />
      </p>
    </td>
  </tr>
</table>

<h2 align="center"><samp>&gt;_ ENGINEERING_PROFILE</samp></h2>

I build production AI systems where reliability, latency, and cost are part of the product spec — not afterthoughts. Over 5+ years I have shipped 20+ AI deployments across startups, enterprises, and global consulting, spanning agentic workflows, enterprise RAG, real-time computer vision, and cloud MLOps. The through-line is turning ambiguous AI ideas into measurable outcomes: up to 70% efficiency gains, 99.9% uptime, and open-source tools used by thousands of developers.

| Signal | Evidence |
| :--- | :--- |
| **Ecosystem contributor** | Official **LangChain Ecosystem** · `langchain-dynamic-tools-middleware` · 80.5% token reduction, 122× faster selection |
| **Production experience** | **5+ years** across AI systems engineering, solution architecture, and applied ML |
| **Platforms delivered** | **20+ AI deployments** for startups, enterprises, and global consulting engagements |
| **Operational impact** | Up to **70% efficiency gain** across automated review, agentic workflows, and insight generation |
| **System reliability** | **99.9% production uptime** on high-throughput FastAPI, AWS Bedrock, and GCP Vertex AI |
| **Global AI competitions** | **1st place** — Rocket Capital Global AI Quantitative Forecasting (5,000+ participants) |
| **Open-source reach** | **7,000+ global downloads** of published super-resolution Python packages |

<h2 align="center"><samp>&gt;_ CORE_STACK</samp></h2>

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <h4>Agentic AI &amp; Generative Workflows</h4>
      <p>
        <img src="https://img.shields.io/badge/LangGraph-000000?style=flat-square&amp;logo=langchain&amp;logoColor=white" alt="LangGraph" />
        <img src="https://img.shields.io/badge/CrewAI-FF5A1F?style=flat-square" alt="CrewAI" />
        <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&amp;logo=langchain&amp;logoColor=white" alt="LangChain" />
        <img src="https://img.shields.io/badge/FastMCP-24292E?style=flat-square" alt="FastMCP" />
        <img src="https://img.shields.io/badge/Google_ADK-4285F4?style=flat-square&amp;logo=google&amp;logoColor=white" alt="Google ADK" />
        <img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=black" alt="Hugging Face" />
        <img src="https://img.shields.io/badge/Diffusers-FF9900?style=flat-square" alt="Diffusers" />
        <img src="https://img.shields.io/badge/vLLM_/_Ollama-000000?style=flat-square" alt="vLLM and Ollama" />
      </p>
      <h4>Data Science &amp; Machine Learning</h4>
      <p>
        <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&amp;logo=pytorch&amp;logoColor=white" alt="PyTorch" />
        <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&amp;logo=tensorflow&amp;logoColor=white" alt="TensorFlow" />
        <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&amp;logo=scikitlearn&amp;logoColor=white" alt="scikit-learn" />
        <img src="https://img.shields.io/badge/XGBoost-158CBA?style=flat-square" alt="XGBoost" />
        <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&amp;logo=opencv&amp;logoColor=white" alt="OpenCV" />
        <img src="https://img.shields.io/badge/MediaPipe-0097A7?style=flat-square" alt="MediaPipe" />
        <img src="https://img.shields.io/badge/Pandas-150458?style=flat-square&amp;logo=pandas&amp;logoColor=white" alt="Pandas" />
        <img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&amp;logo=numpy&amp;logoColor=white" alt="NumPy" />
      </p>
    </td>
    <td width="50%" valign="top">
      <h4>Enterprise RAG &amp; Vector Search</h4>
      <p>
        <img src="https://img.shields.io/badge/Qdrant-DC2626?style=flat-square" alt="Qdrant" />
        <img src="https://img.shields.io/badge/Pinecone-000000?style=flat-square" alt="Pinecone" />
        <img src="https://img.shields.io/badge/Hybrid_Search-0F172A?style=flat-square" alt="Hybrid Search" />
        <img src="https://img.shields.io/badge/Contextual_RAG-4F46E5?style=flat-square" alt="Contextual RAG" />
        <img src="https://img.shields.io/badge/Re--ranking-059669?style=flat-square" alt="Re-ranking" />
      </p>
      <h4>Cloud, MLOps &amp; Production Systems</h4>
      <p>
        <img src="https://img.shields.io/badge/AWS_Bedrock-232F3E?style=flat-square&amp;logo=amazonwebservices&amp;logoColor=white" alt="AWS Bedrock" />
        <img src="https://img.shields.io/badge/GCP_Vertex_AI-4285F4?style=flat-square&amp;logo=googlecloud&amp;logoColor=white" alt="GCP Vertex AI" />
        <img src="https://img.shields.io/badge/Microsoft_Azure-0078D4?style=flat-square&amp;logo=microsoftazure&amp;logoColor=white" alt="Microsoft Azure" />
        <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&amp;logo=fastapi&amp;logoColor=white" alt="FastAPI" />
        <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&amp;logo=docker&amp;logoColor=white" alt="Docker" />
        <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&amp;logo=githubactions&amp;logoColor=white" alt="GitHub Actions" />
        <img src="https://img.shields.io/badge/MLflow-0194E2?style=flat-square&amp;logo=mlflow&amp;logoColor=white" alt="MLflow" />
        <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&amp;logo=postgresql&amp;logoColor=white" alt="PostgreSQL" />
      </p>
    </td>
  </tr>
</table>

<h2 align="center"><samp>&gt;_ HONORS_AND_CREDENTIALS</samp></h2>

- **1st Place Winner — Rocket Capital Global AI Quantitative Forecasting Challenge**<br/>
  <sub>Ranked #1 out of 5,000+ international participants</sub>
- **Top 10 Finalist + Cash Prize — Citi Bank Global AI Hackathon**<br/>
  <sub>Global AI hackathon · cash prize awarded</sub>
- **Top 8 Finalist — Accenture AI Hackathon**<br/>
  <sub>Placed in the top eight out of 1,200+ engineering teams</sub>
- **Stanford University — Machine Learning Specialization**<br/>
  <sub>Supervised learning, model evaluation, and applied ML foundations</sub>
- **IBM — Deep Learning &amp; PyTorch Professional Certification**<br/>
  <sub>Neural networks, computer vision, and production model development</sub>

<h2 align="center"><samp>&gt;_ ACTIVITY_MATRIX</samp></h2>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RauhanAhmed/RauhanAhmed/output/github-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/RauhanAhmed/RauhanAhmed/output/github-snake.svg" />
    <img src="https://raw.githubusercontent.com/RauhanAhmed/RauhanAhmed/output/github-snake.svg" width="100%" alt="Contribution snake animation" />
  </picture>
  <br/>
  <sub>Contribution activity · regenerated every 6 hours by GitHub Actions</sub>
</p>

<h2 align="center"><samp>&gt;_ LET'S_BUILD_SOMETHING</samp></h2>

<p align="center">
  Building an AI product and need an engineer who can own the architecture end-to-end — from agent design and retrieval quality to production rollout? I am open to <b>AI consulting, product engineering, and technical leadership</b>.
</p>

<p align="center">
  <a href="https://github.com/RauhanAhmed"><b>Follow on GitHub&nbsp;→</b></a>
  &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/rauhan-ahmed/"><b>Connect on LinkedIn&nbsp;→</b></a>
</p>

<p align="center">
  <a href="https://rauhanahmed.in"><img src="./assets/connect-website.svg" height="40" alt="Website — rauhanahmed.in" /></a>
  &nbsp;
  <a href="https://www.linkedin.com/in/rauhan-ahmed/"><img src="./assets/connect-linkedin.svg" height="40" alt="LinkedIn — Rauhan Ahmed" /></a>
  &nbsp;
  <a href="https://huggingface.co/Rauhan"><img src="./assets/connect-huggingface.svg" height="40" alt="Hugging Face — Rauhan" /></a>
  &nbsp;
  <a href="mailto:rauhaan.siddiqui@gmail.com"><img src="./assets/connect-email.svg" height="40" alt="Email — Get in touch" /></a>
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=RauhanAhmed&amp;label=PROFILE+VIEWS&amp;color=ff2b5f&amp;style=flat-square" alt="Profile views" />
</p>

<p align="center">
  <sub><code>hero.svg</code> and <code>telemetry.svg</code> are rendered from live GitHub data by a custom Python + GitHub Actions pipeline · refreshed every 6 hours · zero fragile stat cards</sub>
</p>