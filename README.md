# KestrelOps Change Intelligence Core

KestrelOps Change Intelligence Core is a proof-of-concept (POC) platform for analyzing infrastructure and application changes before deployment.

The goal is to provide:

- Risk Assessment
- Confidence Scoring
- AI-Powered Change Explanations
- Change Intelligence Workflows
- Future Kubernetes and GitOps Integration

---

# Vision

Traditional change management relies heavily on manual reviews and subjective decision-making.

KestrelOps aims to provide an intelligent change analysis engine that can:

- Analyze proposed changes
- Estimate operational risk
- Assess confidence in recommendations
- Explain decisions using AI
- Support automated approval workflows

---

# Version

Current Version:

```text
v0.1.0
```

Status:

```text
Proof of Concept (POC)
```

---

# Technology Stack

| Component | Technology |
|------------|-----------|
| Language | Python 3.11 |
| API Framework | Flask |
| Workflow Engine | LangGraph |
| LLM Framework | LangChain |
| Local AI | Ollama |
| Containerization | Docker |
| Orchestration | Docker Compose |
| Testing | PyTest |

---

# Architecture

```text
                +-------------------+
                | Sample JSON Input |
                +---------+---------+
                          |
                          v

                +-------------------+
                | Flask REST API    |
                +---------+---------+
                          |
         +----------------+----------------+
         |                                 |
         v                                 v

+-------------------+          +-------------------+
| Risk Score Engine |          | Confidence Engine |
+---------+---------+          +---------+---------+
          |                              |
          +--------------+---------------+
                         |
                         v

                +-------------------+
                | LangGraph Flow    |
                +---------+---------+
                          |
                          v

                +-------------------+
                | Ollama + LLM      |
                +---------+---------+
                          |
                          v

                  Change Analysis
```

---

# Repository Structure

```text
change-intelligence-core
│
├── docker-compose.yml
├── README.md
│
├── app
│   ├── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   │
│   ├── api
│   ├── scoring
│   ├── llm
│   ├── workflow
│   ├── models
│   └── utils
│
├── data
│
├── tests
│
└── docs
```

---

# Features

## v0.1 Features

### Change Analysis API

REST API endpoint for analyzing change events.

### Risk Score Engine

Risk scoring based on:

- Production environment
- Service criticality
- Number of affected nodes
- Previous failures
- Rollback availability

### Confidence Score Engine

Calculates confidence based on:

- Completeness of change information
- Required metadata presence

### AI-Powered Explanation

Uses:

- Ollama
- LangChain
- LangGraph

to generate a human-readable explanation.

---

# API Endpoints

## Health Check

```http
GET /health
```

Response:

```json
{
  "status": "healthy"
}
```

---

## Analyze Change

```http
POST /analyze-change
```

Sample Request:

```json
{
  "change_id": "CHG-1001",
  "service": "payment-api",
  "environment": "production",
  "change_type": "deployment",
  "affected_nodes": 8,
  "criticality": "high",
  "rollback_available": true,
  "previous_failures": 2
}
```

Sample Response:

```json
{
  "risk_score": 100,
  "confidence_score": 90,
  "analysis": "High-risk production deployment affecting multiple nodes with historical failures."
}
```

---

# Local Development

## Clone Repository

```bash
git clone https://github.com/KestrelOps/change-intelligence-core.git

cd change-intelligence-core
```

---

## Create Virtual Environment

### Windows PowerShell

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

---

## Install Dependencies

```powershell
pip install -r app\requirements.txt
```

---

## Start the Application

```powershell
cd app

python main.py
```

---

## Verify API

Browser:

```text
http://localhost:5000/health
```

PowerShell:

```powershell
Invoke-RestMethod `
    -Uri http://localhost:5000/health `
    -Method Get
```

Expected:

```json
{
  "status": "healthy"
}
```

---

# Docker Deployment

Build and start:

```bash
docker compose up --build
```

Check running containers:

```bash
docker ps
```

---

# Ollama Setup

Pull a local model:

```bash
ollama pull llama3.2
```

Verify:

```bash
ollama list
```

---

# Development Workflow

Create a feature branch:

```bash
git checkout -b feature/v0.1-core-engine
```

Commit changes:

```bash
git add .

git commit -m "Add change intelligence core components"

git push
```

---

# Roadmap

## v0.2

- Knowledge Graph
- Neo4j Integration
- Service Dependency Mapping
- Blast Radius Scoring
- Historical Change Correlations

## v0.3

- Kubernetes Integration
- Helm Analysis
- ArgoCD Events
- Prometheus Alerts

## v1.0

- Multi-Agent Change Intelligence
- Approval Copilot
- Predictive Failure Analysis
- Enterprise Dashboard

---

# Future Vision

```text
Raw Change Event
        ↓
Risk Analysis
        ↓
Dependency Intelligence
        ↓
Knowledge Graph
        ↓
Agentic Reasoning
        ↓
Approval Recommendation
        ↓
Operational Insights
```

---

# License

MIT License

---

# Author
Viswanath Ponnuru

KestrelOps

Building AI-Powered Change Intelligence.
