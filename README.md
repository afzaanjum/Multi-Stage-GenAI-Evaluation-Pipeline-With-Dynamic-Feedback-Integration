# Multi-Stage GenAI Evaluation Pipeline with Dynamic Feedback Integration

## Overview

This project presents a **Multi-Stage Generative AI Evaluation Pipeline** designed to evaluate, analyze, and iteratively improve AI-generated software architectures through dynamic feedback integration.

Modern Large Language Models (LLMs) can generate software architecture designs from natural language prompts. However, generated architectures often contain structural flaws such as cyclic dependencies, missing components, isolated services, poor modularity, and scalability issues.

This project introduces an automated evaluation framework that combines:

- Graph-based architecture analysis
- Rule-based validation
- LLM-as-a-judge evaluation
- Severity-aware scoring
- Dynamic prompt refinement
- Iterative architecture improvement

The system evaluates generated architectures, identifies weaknesses, computes quality scores, and continuously improves the architecture through a feedback loop until acceptable quality thresholds are achieved.

---

# Objectives

The primary objectives of this project are:

- Automatically evaluate AI-generated software architectures
- Detect architectural flaws and dependency issues
- Analyze graph structure and service relationships
- Apply rule-based architectural validation
- Integrate LLM critique for qualitative evaluation
- Compute weighted architecture quality scores
- Refine prompts dynamically using detected issues
- Improve architecture quality iteratively

---

# Features

## Multi-Stage Evaluation Pipeline

The project evaluates architectures in multiple stages:

1. Architecture Generation
2. Graph-Based Analysis
3. Rule-Based Validation
4. LLM-Based Critique
5. Severity-Based Scoring
6. Dynamic Prompt Refinement
7. Iterative Re-evaluation

---

## Graph-Based Analysis

The architecture is converted into a dependency graph using NetworkX.

The system analyzes:

- Cyclic dependencies
- Fan-in and fan-out
- Node connectivity
- Longest dependency path
- Average graph degree
- Isolated/orphan services

---

## Rule-Based Validation

The rule engine validates architectural best practices such as:

- Each service should have a database
- Services should define communication protocols
- No cyclic dependencies
- No isolated services
- Required infrastructure components must exist

---

## LLM-as-a-Judge Evaluation

An LLM evaluates generated architectures and provides:

- Architectural critique
- Weakness identification
- Improvement recommendations
- Numerical quality score

The system supports:
- Groq API integration
- Mock fallback evaluation if API key is unavailable

---

## Dynamic Feedback Integration

If the generated architecture receives a low score, the system:

- Extracts detected flaws
- Refines the prompt automatically
- Regenerates an improved architecture
- Re-runs the evaluation pipeline

This creates an iterative self-improving architecture generation system.

---

# System Architecture

The evaluation framework follows the architecture below:

```text
User Prompt
     ↓
Architecture Generator
     ↓
Graph Analysis
     ↓
Rule Engine
     ↓
LLM Judge
     ↓
Scoring Engine
     ↓
Feedback Refinement
     ↓
Regenerated Architecture
```

---

# Project Structure

```text
GENAI_PROJECT/
│
├── arch_eval/
│   ├── graph_analysis.py
│   ├── llm_judge.py
│   ├── pipeline.py
│   ├── prompt_refiner.py
│   ├── rule_engine.py
│   ├── scorer.py
│   └── visualizer.py
│
├── app.py
├── run_cli.py
├── schema.py
├── requirements.txt
├── architecture_graph.png
└── README.md
```

---

# File Descriptions

| File | Description |
|---|---|
| `pipeline.py` | Main orchestration pipeline |
| `graph_analysis.py` | Graph dependency analysis |
| `rule_engine.py` | Rule validation engine |
| `llm_judge.py` | LLM critique and evaluation |
| `prompt_refiner.py` | Dynamic prompt refinement |
| `scorer.py` | Weighted scoring system |
| `visualizer.py` | Architecture graph visualization |
| `run_cli.py` | Command-line execution |
| `app.py` | Main application entry |
| `schema.py` | Architecture schema definitions |

---

# Technologies Used

## Programming Language

- Python

## Libraries

- NetworkX
- Matplotlib
- Pydantic
- dotenv

## AI & Evaluation

- Groq API
- LLM-as-a-Judge Evaluation
- Prompt Engineering

---

# Installation

## Clone Repository

```bash
git clone https://github.com/afzaanjum/Multi-Stage-GenAI-Evaluation-Pipeline-With-Dynamic-Feedback-Integration.git
```

```bash
cd Multi-Stage-GenAI-Evaluation-Pipeline-With-Dynamic-Feedback-Integration
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Never upload the `.env` file to GitHub.

---

# Running the Project

## Run CLI Version

```bash
python run_cli.py
```

---

## Run Application

```bash
python app.py
```

---

# Example Workflow

## Input Prompt

```text
Design a scalable e-commerce software architecture.
```

---

## Generated Architecture

The system generates services such as:

- API Gateway
- User Service
- Order Service
- Inventory Service
- Payment Service
- Database Layer

---

## Evaluation

The system performs:

- Dependency graph analysis
- Rule validation
- LLM critique
- Quality scoring

---

## Feedback Loop

Detected flaws are converted into feedback:

```text
Avoid cyclic dependencies.
Ensure all services define databases.
Reduce excessive service coupling.
```

The prompt is refined and architecture is regenerated automatically.

---

# Scoring Formula

The final architecture score is computed using weighted evaluation metrics:

```text
Final Score =
0.5 × Graph Score +
0.3 × Rule Score +
0.2 × LLM Score
```

---

# Sample Evaluation Results

| Architecture Type | Initial Score | Final Score |
|---|---:|---:|
| E-Commerce Platform | 0.52 | 0.86 |
| Social Media System | 0.48 | 0.84 |
| Cloud IoT Platform | 0.55 | 0.89 |
| Healthcare System | 0.50 | 0.85 |

---

# Key Contributions

This project contributes:

- A complete multi-stage architecture evaluation framework
- Integration of graph theory with Generative AI evaluation
- Dynamic feedback-driven architecture improvement
- Automated architecture critique using LLMs
- Hybrid evaluation combining symbolic and neural methods

---

# Future Improvements

Potential future enhancements include:

- Multi-agent evaluation systems
- Advanced architecture optimization
- Real-time architecture visualization dashboard
- Kubernetes deployment support
- Retrieval-Augmented Generation (RAG)
- Architecture benchmarking datasets
- Fine-tuned architecture evaluation models

---

# Research Relevance

This project relates to the following research domains:

- Generative AI
- Software Architecture Analysis
- LLM Evaluation
- AI Feedback Systems
- Graph Neural Analysis
- AI-Assisted Software Engineering

---

# Author

## Afza Anjum

- FAST NUCES
- Generative AI Course Faculty
- Open-source Python ecosystem
- Groq API
- NetworkX contributors

---
