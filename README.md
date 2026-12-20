### I build the backends machine learning runs on and, lately, the harness agents run in.

I'm Pranesh, an ML engineer living in Bengaluru, with six and a half years of production Python behind me.

[![Website](https://img.shields.io/badge/Website-30363d?style=flat-square)](https://mukhopadhyay.is-a.dev)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-30363d?style=flat-square)](https://www.linkedin.com/in/praneshmukhopadhyay)
[![Kaggle](https://img.shields.io/badge/Kaggle-30363d?style=flat-square)](https://www.kaggle.com/praneshmukhopadhyay)
[![Email](https://img.shields.io/badge/Email-30363d?style=flat-square)](mailto:pranesh.mukhopadhyay@outlook.com)

<!-- Keep the wide dark map first: for anyone with a fixed dark theme, GitHub ignores the width and shows the first dark source. -->
<picture>
  <source media="(prefers-color-scheme: dark) and (min-width: 769px)" srcset="assets/map-dark.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/map-dark-phone.svg">
  <source media="(max-width: 768px)" srcset="assets/map-light-phone.svg">
  <img src="assets/map-light.svg" width="100%" alt="A map linking seven projects to their tools. Agent harness, from scratch, being built now: sandbox, policies, skills, artifacts, LLMs. Agentic RAG, checks its own answers: Qdrant vector DB, LangGraph, LangChain, LLMs, PyTorch, scikit-learn, Docker. Onboarding agents, 16–20 hours saved a week: LangChain, async FastAPI, Redis, PostgreSQL, LLMs. Order dispatch, 30+ orders a minute: async FastAPI, Celery job queues, real-time batching, Redis, PostgreSQL, Docker. Delivery ETAs, 75% more accurate: async FastAPI, TensorFlow, MLflow, geofence caching, Redis. pyfake, a Python library on PyPI: Pydantic. Synapse, a map of LLM ideas: LLMs. Related skills: LoRA fine-tuning, vLLM, MCP, Kubernetes.">
</picture>

<sub>Big dots are things I've built. Small dots are the tools and ideas behind them. The red one is what I'm on now.</sub>

**Enterprise Agent harness**<br>
Currently building an enterprise agent harness from scratch at my current company, building scalable cloud sandbox environments, policy management, skill plane and an artifact plane all connected to a fail safe LLM orchestration layer.

<!-- **[Agentic RAG](https://github.com/Mukhopadhyay/AgenticRAG-VL)**<br>
Answers questions over PDFs with LangGraph agents that grade what they retrieve, check their own answer and retry. Search runs on Qdrant. The repo also has an embedder I fine-tuned on the same documents. -->

**[pyfake](https://github.com/Mukhopadhyay/pyfake)** <a href="https://pypi.org/project/pyfake/"><img align="absmiddle" alt="PyPI version" src="https://img.shields.io/pypi/v/pyfake?style=flat-square&labelColor=30363d&color=59636e&label=pypi"></a> <a href="https://github.com/Mukhopadhyay/pyfake/actions/workflows/test.yml"><img align="absmiddle" alt="Test status" src="https://img.shields.io/github/actions/workflow/status/Mukhopadhyay/pyfake/test.yml?branch=master&style=flat-square&labelColor=30363d&color=59636e&label=tests"></a><br>
Reads a Pydantic model and returns fake data that passes its validation. `uv add pyfake` or [read the docs](https://mukhopadhyay.is-a.dev/pyfake/).

**[Synapse](https://github.com/Mukhopadhyay/synapse)** <a href="https://synapse-kappa-three.vercel.app"><img align="absmiddle" alt="Open the live map" src="https://img.shields.io/website?url=https%3A%2F%2Fsynapse-kappa-three.vercel.app&style=flat-square&labelColor=30363d&label=map&up_message=live&up_color=59636e"></a><br>
The same idea as the map above, for LLM concepts: what to read first, and what builds on it.

**Dispatch, ETAs and SKU onboarding Agents**<br>
Built for a delivery business at Spiritzone, 2021 to 2026. [More on my site](https://mukhopadhyay.is-a.dev/experience)
