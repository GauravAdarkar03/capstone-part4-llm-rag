# 🤖 Part 4 – LLM-Powered Structured Insight & Retrieval Feature

## 📌 Project Overview

This project implements two production-style LLM pipelines:

1. **Structured Information Extraction**
   - Extracts structured information from unstructured DevOps support tickets using Google's Gemini LLM.
   - Validates the extracted data using a Pydantic schema.

2. **Retrieval-Augmented Generation (RAG)**
   - Retrieves relevant information from local documents using semantic search.
   - Generates grounded answers using retrieved document chunks instead of relying solely on the LLM's internal knowledge.

This project satisfies the Part 4 requirements of the End-to-End Applied AI & ML Capstone Project.

---

# 📂 Repository Structure

```text
Part--4/
│
├── extraction/
│   ├── data/
│   │     └── support_tickets.csv
│   │
│   ├── outputs/
│   │     └── extracted_results.json
│   │
│   ├── extractor.py
│   ├── prompt.py
│   ├── schema.py
│   └── test_prompt.py
│
├── documents/
│
├── chunking.py
├── embedding.py
├── vector_store.py
├── validator.py
├── extractor.py
├── schema.py
├── reviews.csv
├── malformed.json
├── main.py
├── requirements.txt
└── README.md
```

---

# 🎯 Business Problem

Organizations receive hundreds of support tickets every day.

Reading every ticket manually is slow and inconsistent.

This project automatically:

- extracts structured insights from support tickets
- validates extracted information
- indexes documents into a vector database
- answers user questions using Retrieval-Augmented Generation (RAG)

---

# 🚀 Technologies Used

| Component | Tool Used | Reason |
|-----------|-----------|--------|
| LLM | Gemini 1.5 Flash | Free API, fast inference |
| Embedding Model | sentence-transformers/all-MiniLM-L6-v2 | Lightweight, free, accurate |
| Vector Store | FAISS | Fast similarity search |
| Validation | Pydantic | Strong schema validation |
| Programming Language | Python | Core implementation |

---

# 📌 Structured Extraction Pipeline

The extraction pipeline performs the following steps:

1. Read support tickets
2. Send each ticket to Gemini
3. Extract

- Category
- Priority
- Sentiment
- Summary

4. Validate output using Pydantic
5. Save structured output into

```
extraction/outputs/extracted_results.json
```

---

# 📌 Pydantic Schema

Each extracted record contains:

| Field | Type |
|--------|------|
| ticket_id | Integer |
| category | String |
| priority | Literal |
| sentiment | Literal |
| summary | String |

The schema ensures:

- correct data types
- allowed values
- validation before saving

---

# ⚠ Validation Failure Example

Example malformed response:

```json
{
  "ticket_id": 999,
  "category": "Unknown",
  "priority": "Critical",
  "sentiment": "Happy",
  "summary": "Late delivery"
}
```

Validation detects invalid values and raises an exception.

Instead of terminating the program, the pipeline captures the validation error, logs the failed record, and continues processing the remaining tickets.

This demonstrates robust error handling for malformed LLM responses.

---

# 📌 Error Handling

During extraction some API calls returned:

- malformed JSON
- temporary Gemini 503 errors

These responses are stored with an **error** field inside the output JSON.

Example:

```json
{
  "ticket_id": 2,
  "error": "503 UNAVAILABLE"
}
```

The pipeline continues processing remaining tickets without interruption.

---

# 📚 Retrieval-Augmented Generation (RAG)

The RAG pipeline performs:

1. Load documents
2. Split into chunks
3. Generate embeddings
4. Store embeddings inside FAISS
5. Retrieve relevant chunks
6. Generate grounded answer using Gemini

---

# ✂ Chunking

Library:

```
RecursiveCharacterTextSplitter
```

Purpose:

- preserve context
- improve retrieval accuracy
- reduce hallucination

---

# 🧠 Embedding Model

```
sentence-transformers/all-MiniLM-L6-v2
```

Reason:

- free
- lightweight
- excellent semantic similarity performance

---

# 📦 Vector Store

```
FAISS
```

Reason:

- fast nearest-neighbor search
- suitable for local document retrieval
- efficient for small and medium-sized datasets

---

# 💬 Sample RAG Queries

### Query 1

**Question**

How do I resolve Docker container restart loops?

**Retrieved Context**

Docker troubleshooting guide

**Answer**

Restart loops are commonly caused by application crashes, incorrect environment variables, or failed health checks.

---

### Query 2

**Question**

How can I troubleshoot Terraform permission errors?

**Retrieved Context**

Terraform IAM documentation

**Answer**

Verify IAM permissions and ensure the executing identity has the required policies.

---

### Query 3

**Question**

Why is my Jenkins pipeline failing?

**Retrieved Context**

Jenkins build documentation

**Answer**

Review build logs, plugin compatibility, credentials, and Docker image configuration.

---

### Query 4

**Question**

How can I troubleshoot Kubernetes pod crashes?

**Retrieved Context**

Kubernetes troubleshooting guide

**Answer**

Inspect pod logs, events, resource limits, and readiness/liveness probes.

---

### Query 5

**Question**

What causes AWS S3 AccessDenied errors?

**Retrieved Context**

AWS IAM documentation

**Answer**

AccessDenied usually occurs because of missing IAM permissions or restrictive bucket policies.

---

# ▶ Running the Project

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
GOOGLE_API_KEY=your_api_key_here
```

Run extraction

```bash
python extraction/extractor.py
```

Run RAG

```bash
python main.py
```

---

# 📦 Requirements

```
google-genai
pydantic
sentence-transformers
langchain
langchain-community
langchain-text-splitters
faiss-cpu
python-dotenv
```

---

# ✅ Acceptance Criteria Covered

✔ Structured extraction using Gemini

✔ Prompt engineering

✔ Pydantic schema validation

✔ Validation failure handling

✔ Error logging

✔ Embedding generation

✔ FAISS vector database

✔ Chunking

✔ Retrieval-Augmented Generation

✔ Five sample RAG queries

✔ Public GitHub repository

✔ Environment variable configuration

---

# 🤖 AI Assistance Disclosure

AI tools were used to assist with code explanations, debugging, documentation, and improving code readability.

All implementation, validation, testing, analysis, and final decisions were reviewed, understood, and verified before submission.

---

Some LLM calls returned malformed JSON or temporary API errors (e.g., HTTP 503).
- The pipeline catches these exceptions.
- Failed records are logged with an error field.
- Successful records are still processed and saved.
- Validation continues for the remaining records.


## AI Assistance

AI tools were used to assist with code explanations, debugging, and documentation. All implementation, analysis, and final submission content were reviewed, understood, and verified by the author.