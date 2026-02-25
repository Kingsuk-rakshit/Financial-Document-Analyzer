# Financial Document Analyzer

## Project Overview

This project is a financial document analysis system built using CrewAI and FastAPI. The original repository contained deterministic bugs, dependency conflicts, architectural issues, and inefficient prompt design. The objective of this submission was not only to make the system functional, but to debug it systematically, resolve architectural weaknesses, and upgrade it to production-grade standards.

The final system is an asynchronous, persistent, multi-agent financial analysis platform using:

FastAPI for API handling
CrewAI for multi-agent orchestration
Groq LLM for inference
Celery for background task execution
Redis (Docker) as a message broker
SQLite with SQLAlchemy for persistent storage

The system now supports concurrent analysis requests, lifecycle tracking, and structured job management.

---

# Architectural Evolution

The original design executed CrewAI synchronously inside the API request handler. This meant that each HTTP request blocked until the full multi-agent analysis completed. Under concurrent usage, this would cause severe scalability issues.

## Architecture Diagram

![Async Financial Document Analyzer Architecture](data/architecture_diagram.png)

---

# Detailed Debugging Report

## 1. Dependency Resolution Failures

The original `requirements.txt` pinned incompatible versions of critical libraries. CrewAI 0.130.0 requires:

* pydantic >= 2.x
* litellm == 1.72.0
* chromadb >= 0.5.x

However, the repository pinned:

* pydantic == 1.10.13
* litellm == 1.40.14
* pypdf == 4.2.0
* click == 8.1.7

This caused pip resolution failures and runtime import crashes. In addition, Python 3.12 introduced incompatibility issues with chromadb and related compiled dependencies.

Resolution involved:

* Removing hard pins for conflicting packages
* Allowing pip to resolve compatible versions
* Stabilizing environment on Python 3.11
* Minimizing requirements to essential packages only

This eliminated dependency conflicts entirely.

---

## 2. Missing Multipart Dependency

FastAPI endpoints using `UploadFile` and `Form` failed during runtime with:

RuntimeError: Form data requires "python-multipart" to be installed.

The root cause was the absence of `python-multipart` in dependencies.

The fix was to explicitly add:

python-multipart

to `requirements.txt`.

---

## 3. Undefined Function in Refactored Service Layer

During refactoring of the analyzer service to support asynchronous processing, the function `save_uploaded_file` was referenced but not defined. This caused a NameError during API execution.

The fix involved:

* Reintroducing the function
* Implementing secure file validation (PDF-only)
* Generating UUID-based filenames
* Ensuring directory auto-creation

---

## 4. Blocking Execution Model

The original code executed CrewAI directly within the FastAPI route. This caused:

* Long-running HTTP requests
* No concurrency support
* Poor scalability
* No job state visibility

This was replaced with a Celery worker model using Redis as the broker. The API now immediately returns a job ID while the analysis runs asynchronously in the background.

---

## 5. Absence of Persistent Storage

The original repository did not store analysis results. If the server restarted, all results were lost.

SQLite integration was implemented using SQLAlchemy. A dedicated `analysis_jobs` table now tracks:

* id
* file_path
* query
* status
* result
* created_at
* started_at
* completed_at
* updated_at

This provides complete persistence and auditability.

---

## 6. No Lifecycle Tracking

Originally, there was no way to determine:

* When a job was created
* When execution began
* How long processing took
* When it completed

Timestamp fields were introduced and updated within the Celery worker lifecycle. This provides full job traceability.

---

## 7. Prompt Reliability and Hallucination Risk

The initial prompt design did not strictly enforce document-grounded reasoning. There was risk of hallucinated financial insights.

Prompts were refactored to:

* Explicitly require document-based extraction
* Prohibit fabrication
* Structure financial analysis categories clearly
* Introduce a verification agent to cross-check outputs

This significantly improved reliability.

---

## 8. Lack of Structured API Contracts

Original endpoints returned raw dictionaries without validation.

Pydantic schemas were introduced to:

* Enforce response models
* Improve API documentation clarity
* Guarantee response consistency

---

# Setup Instructions

## 1. Clone Repository

```
git clone <your-repo-link>
cd financial-document-analyzer
```

---

## 2. Create Virtual Environment (Python 3.11 Recommended)

```
python -m venv venv
venv\Scripts\activate   (Windows)
```

---

## 3. Install Dependencies

```
pip install -r requirements.txt
```

---

## 4. Create `.env` File

```
GROQ_API_KEY=your_groq_api_key_here
```

---

## 5. Start Redis Using Docker

```
docker run -d -p 6379:6379 --name financial-redis redis:latest
```

Verify:

```
docker ps
```

---

## 6. Start Celery Worker (Terminal 1)

```
venv\Scripts\activate
celery -A app.celery_worker.celery_app worker --loglevel=info --pool=solo
```

Windows requires `--pool=solo`.

---

## 7. Start FastAPI Server (Terminal 2)

```
venv\Scripts\activate
uvicorn app.main:app --reload
```

---

## 8. Open API Documentation

```
http://127.0.0.1:8000/docs
```

---

# API Documentation

## POST `/analyze`

Uploads a PDF and creates an analysis job.

### Request (multipart/form-data)

* file: PDF file
* query: string

### Response

```
{
  "status": "queued",
  "job_id": "uuid"
}
```

---

## GET `/result/{job_id}`

Retrieves job status and result.

### Response

```
{
  "job_id": "uuid",
  "status": "completed",
  "result": "Full verification report...",
  "created_at": "timestamp",
  "started_at": "timestamp",
  "completed_at": "timestamp"
}
```

### Status Values

* pending
* running
* completed
* failed

---

# Screenshots

Place the following images inside your project:

```
financial-document-analyzer/
│
├── data/
│   ├── post_method.png
│   └── get_method.png
```

## POST `/analyze` – Swagger UI Preview

![POST Endpoint Preview](data/post_method.png)

---

## GET `/result/{job_id}` – Swagger UI Preview

![GET Endpoint Preview](data/get_method.png)

![GET Endpoint Preview](data/get_method-1.png)

---

# Bonus Implementation

## Queue Worker Model

Implemented using:

* Celery
* Redis (Docker container)

This enables:

* Concurrent request handling
* Non-blocking API
* Background AI execution

---

## Database Integration

Implemented using:

* SQLite (file-based, auto-created)
* SQLAlchemy ORM

Features:

* Persistent job storage
* Lifecycle timestamps
* Result tracking
* Status monitoring

---

# Project Structure

```
financial-document-analyzer/
│
├── app/
│   ├── main.py
│   ├── api/routes.py
│   ├── core/config.py
│   ├── crew/
│   ├── services/analyzer_service.py
│   ├── database.py
│   ├── models.py
│   ├── celery_worker.py
│   └── schemas/request_schema.py
│
├── data/
│   ├── post_method.png
│   └── get_method.png
│
├── requirements.txt
├── .env
└── README.md
```

---

# Final System Capabilities

The final system supports concurrent financial document analysis, persistent storage, lifecycle tracking, structured validation, and background execution. It transforms the original unstable codebase into a scalable, production-oriented AI analysis platform.

---