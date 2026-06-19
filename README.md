# LLM Chat API

A simple FastAPI-based backend application that integrates with OpenRouter Large Language Models (LLMs).

This project demonstrates how to:

* Build APIs using FastAPI
* Validate requests using Pydantic
* Secure API keys using environment variables
* Integrate OpenRouter/OpenAI SDK
* Log requests using unique request IDs
* Create health check endpoints
* Test APIs using Swagger UI

---

# Project Overview

This application acts as a backend service between a user and a Large Language Model (LLM).

When a user sends a message:

1. FastAPI receives the request.
2. Pydantic validates the input.
3. The request is sent to OpenRouter.
4. The selected LLM generates a response.
5. FastAPI returns the response to the user.

### Architecture

```text
User
  ↓
FastAPI API
  ↓
OpenRouter
  ↓
LLM Model
  ↓
Response
  ↓
User
```

---

# Project Structure

```text
llm-chat-api/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
└── .env.example
```

---

# Prerequisites

Before running this project, ensure you have:

* Python 3.10 or higher
* Git
* OpenRouter API Key

---

# Step 1: Clone the Repository

Open a terminal and run:

```bash
git clone <repository-url>
cd llm-chat-api
```

Example:

```bash
git clone https://github.com/your-username/llm-chat-api.git
cd llm-chat-api
```

---

# Step 2: Create a Virtual Environment

A virtual environment keeps project dependencies isolated.

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python -m venv venv
source venv/bin/activate
```

After activation you should see:

```text
(venv)
```

at the beginning of your terminal.

---

# Step 3: Install Dependencies

Install all required packages:

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install fastapi uvicorn openai python-dotenv
```

---

# Step 4: Configure Environment Variables

Create a file named:

```text
.env
```

in the project root directory.

Add your OpenRouter API Key:

```env
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

### Why use a .env file?

API keys should never be hardcoded into source code.

Using environment variables:

* Keeps secrets secure
* Prevents accidental GitHub exposure
* Follows industry best practices

---

# Step 5: Start the FastAPI Server

Run:

```bash
uvicorn main:app --reload
```

If successful, you will see:

```text
INFO: Uvicorn running on http://127.0.0.1:8000
```

---

# Step 6: Open Swagger Documentation

Open your browser:

```text
http://127.0.0.1:8000/docs
```

FastAPI automatically generates interactive API documentation.

You can test endpoints directly from the browser without using Postman.

---

# Understanding the Endpoints

## 1. Health Endpoint

### URL

```text
GET /health
```

### Purpose

The health endpoint checks whether the application is running properly.

It is commonly used by:

* Kubernetes
* Docker
* Load Balancers
* Monitoring Systems

### Test It

1. Open Swagger UI.
2. Expand **GET /health**.
3. Click **Try it out**.
4. Click **Execute**.

Expected Response:

```json
{
  "status": "ok"
}
```

If you receive this response, your FastAPI application is healthy and running correctly.

---

## 2. Chat Endpoint

### URL

```text
POST /chat
```

### Purpose

This endpoint sends a user message to the LLM and returns the generated response.

### Test It

1. Open Swagger UI.
2. Expand **POST /chat**.
3. Click **Try it out**.
4. Enter:

```json
{
  "message": "What is FastAPI?",
  "temperature": 0
}
```

5. Click **Execute**.

### Example Response

```json
{
  "reply": "FastAPI is a modern, high-performance web framework...",
  "request_id": "98e45593",
  "model_used": "model-name",
  "tokens_used": 87
}
```

---

# Logging

Each request receives a unique Request ID.

Example:

```text
[98e45593] Received: What is FastAPI?
[98e45593] Tokens used: 87
```

This helps developers trace and debug requests in production systems.

---

# Request Flow

```text
Client Request
      ↓
FastAPI Endpoint
      ↓
Pydantic Validation
      ↓
OpenRouter API
      ↓
LLM Processing
      ↓
Response Returned
```

---

# Technologies Used

* Python
* FastAPI
* Pydantic
* OpenRouter
* OpenAI SDK
* Python Dotenv
* Uvicorn

---

# Learning Outcomes

After completing this project, students will understand:

* API Development using FastAPI
* Request and Response Validation
* Environment Variable Management
* OpenRouter Integration
* Logging and Monitoring
* Health Check Endpoints
* Swagger Documentation
* Production-Style AI Backend Development

---

# Future Enhancements

Possible improvements include:

* Conversation History
* Chat Memory
* Authentication & Authorization
* Rate Limiting
* Database Integration
* RAG (Retrieval-Augmented Generation)
* Docker Deployment
* Cloud Deployment (AWS/Azure/GCP)

---

# License

This project is intended for learning and educational purposes.
