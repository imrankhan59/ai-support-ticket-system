# AI Support Ticket Classification and Resolution System

An end-to-end AI-powered customer support system designed to automatically classify support tickets, generate knowledge-grounded resolutions, and route uncertain cases to human reviewers.

The project focuses on building a production-oriented AI application that balances accuracy, latency, cost, security, and maintainability.

## Project Objectives

- Automatically classify customer support tickets.
- Reduce unnecessary LLM calls using lightweight local models.
- Route low-confidence predictions to an LLM.
- Generate grounded resolutions using Retrieval-Augmented Generation (RAG).
- Enable human review when automated decisions require intervention.
- Provide separate customer and employee interfaces.
- Enforce authentication and role-based access control.

## System Architecture

The application follows a modular monolith architecture with separate frontend, backend, AI services, and database layers.

```text
React + TypeScript Frontend
            |
       FastAPI Backend
            |
   Authentication & RBAC
            |
   Hybrid Classification
      /             \
Local ML Model    LLM Fallback
      \             /
     Final Classification
            |
      RAG Resolution
            |
       Human Review
            |
      Final Response
```

The diagram represents the target architecture, including planned components.

## AI Classification Approach

The classification pipeline combines a lightweight local classifier with an LLM fallback.

1. Convert the ticket subject and description into embeddings using MiniLM.
2. Predict the ticket category using Logistic Regression.
3. Evaluate the prediction confidence.
4. Accept the local prediction when confidence meets the configured threshold.
5. Route low-confidence predictions to the LLM.
6. Flag unsuccessful LLM classifications for human review.

The current confidence threshold is 0.65, selected through validation experiments.

## Model Experimentation

Multiple classification approaches were evaluated before selecting the hybrid architecture.

| Approach | Validation Accuracy |
|---|---:|
| TF-IDF + Logistic Regression | 87.5% |
| TF-IDF + Naive Bayes | 87.5% |
| TF-IDF + Linear SVM | 87.5% |
| MiniLM + Logistic Regression | 95.0% |
| MiniLM + Linear SVM | 95.0% |
| Fine-tuned DistilBERT | 85.0% |
| Fine-tuned BERT | 87.5% |
| LLM Classification | 100% |

These results were obtained on a synthetic validation dataset containing 40 support tickets.

### Hybrid Classification Results

The selected hybrid architecture was evaluated on a separate test set containing 41 tickets.

| Metric | Local Classifier | Hybrid Classifier |
|---|---:|---:|
| Accuracy | 92.68% | 97.56% |
| Macro F1 Score | 90.29% | 96.83% |
| Correct Predictions | 38/41 | 40/41 |

The hybrid approach avoided approximately 61% of LLM calls compared with routing every ticket to an LLM.

These are experimental results on a small synthetic dataset and do not represent validated production performance.

## Supported Ticket Categories

- Account Management
- Billing and Payments
- Feature Request
- General Inquiry
- Security
- Subscription Management
- Technical Support

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript, Vite |
| Backend | Python, FastAPI, Pydantic |
| Machine Learning | Scikit-learn, Sentence Transformers |
| Embedding Model | MiniLM |
| LLM | GPT-OSS-20B via Groq |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database Migrations | Alembic |
| Authentication | JWT, Argon2id |
| Authorization | Database-driven RBAC |
| AI Observability | Langfuse |
| Infrastructure | Docker, Docker Compose |
| Dependency Management | uv, npm |
| Version Control | Git, GitHub |

## Project Structure

```text
ai-support-ticket-system/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── alembic/
│   ├── scripts/
│   └── .env.example
├── frontend/
│   ├── src/
│   ├── package.json
│   └── .env.example
├── notebooks/
├── artifacts/
├── data/
├── docs/
├── alembic.ini
├── compose.yaml
├── pyproject.toml
├── uv.lock
└── README.md
```

Datasets and generated model artifacts are maintained locally and excluded from Git.

## Development Progress

### Completed

- [x] Project requirements and architecture planning
- [x] Synthetic dataset generation and validation
- [x] Traditional machine learning experiments
- [x] Embedding-based classification
- [x] Transformer fine-tuning experiments
- [x] LLM classification experiments
- [x] Confidence-based hybrid classification
- [x] FastAPI classification endpoint
- [x] React classification dashboard
- [x] Frontend and backend integration
- [x] PostgreSQL integration
- [x] SQLAlchemy database models
- [x] Alembic database migrations
- [x] Roles and permissions database structure
- [x] Argon2id password hashing
- [x] JWT generation and verification
- [x] Customer registration service and API
- [x] Registration security tests

### In Progress

- [ ] User login service and API
- [ ] Application logging
- [ ] JWT authentication dependencies
- [ ] RBAC enforcement

### Planned

- [ ] Employee account management
- [ ] Customer support interface
- [ ] Ticket persistence and management
- [ ] RAG-based resolution generation
- [ ] LangGraph workflow orchestration
- [ ] Human-in-the-loop review
- [ ] Rate limiting
- [ ] Structured logging and request tracing
- [ ] Automated unit and integration tests
- [ ] Automated AI evaluation and regression testing
- [ ] CI/CD pipelines
- [ ] Production deployment

## Security

The project incorporates security throughout the development lifecycle, including password hashing, JWT validation, database-driven roles and permissions, request validation, and environment-based secret management.

Authentication and authorization enforcement are currently under development. The application is not yet ready for public production deployment.

## Project Status

This project is under active development. Features are implemented incrementally, tested, and maintained through Git version control.

Complete installation and deployment instructions will be added as the application and model artifact setup process mature.