# AI-Powered CRM Assistant

## Project Overview

The AI-Powered CRM Assistant is a full-stack web application designed to help pharmaceutical sales representatives manage Healthcare Professional (HCP) interactions efficiently.

The application allows users to log, view, update, and delete interactions while leveraging AI capabilities powered by LangGraph and Groq LLM to automate CRM tasks and provide intelligent recommendations.

---

## Features

- Log HCP interactions
- View all interactions
- Update interactions
- Delete interactions
- AI-powered assistant
- Summarize CRM interactions
- Recommend follow-up actions
- Suggest next best actions
- AI-assisted interaction management

---

## Tech Stack

### Frontend
- React
- Redux
- Material UI
- Axios

### Backend
- FastAPI
- SQLAlchemy
- MySQL

### AI
- LangGraph
- LangChain
- Groq LLM (Llama 3.1 8B Instant)

---

## Project Structure

```text
frontend/
backend/
README.md
```


---

## Installation

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

---

### 2. Backend Setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment.

**Windows**

```bash
venv\Scripts\activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Start the backend server.

```bash
uvicorn app.main:app --reload
```

---

### 3. Frontend Setup

Open a new terminal.

```bash
cd frontend
npm install
npm run dev
```

---

### 4. Open the Application

Frontend

```
http://localhost:5173
```

Swagger API

```
http://127.0.0.1:8000/docs
```

---

# API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Backend Health Check |
| POST | `/interactions/` | Create a new interaction |
| GET | `/interactions/` | Retrieve all interactions |
| PUT | `/interactions/{id}` | Update an interaction |
| DELETE | `/interactions/{id}` | Delete an interaction |
| POST | `/ai/chat` | AI Assistant Chat |

---

# AI Features

The application integrates LangGraph with the Groq LLM to provide intelligent CRM assistance.

Implemented AI capabilities include:

- Log Interaction
- Edit Interaction
- Summarize Interactions
- Recommend Follow-up
- Next Best Action

---

# Architecture

```
                React + Material UI
                        │
                        │ REST API
                        ▼
                 FastAPI Backend
                        │
        ┌───────────────┴───────────────┐
        │                               │
   MySQL Database               LangGraph Agent
                                        │
                                        ▼
                                  Groq LLM
```

---

# Future Improvements

- User Authentication
- Role-Based Access Control
- Advanced AI Tool Calling
- Analytics Dashboard
- Conversation History
- Export Reports
- Cloud Deployment

---

# Author

**Sai Kumar**

AI-Powered CRM Assistant

Built using React, FastAPI, LangGraph, Groq LLM, SQLAlchemy, and MySQL.