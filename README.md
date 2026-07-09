# AI-First CRM HCP Module

An AI-powered Healthcare CRM application that enables Medical Representatives to log Healthcare Professional (HCP) interactions using Natural Language Processing. The application uses Groq LLM and LangGraph to automatically extract structured CRM data from conversational text and stores it in PostgreSQL.

---

## Features

- AI-powered interaction summarization
- Automatic extraction of HCP details
- Auto-fill CRM form using AI
- Save interactions to PostgreSQL
- View all saved interactions
- Update existing interactions
- Delete interactions
- REST APIs using FastAPI
- LangGraph AI workflow
- Groq LLM integration

---

## Tech Stack

### Frontend
- React.js
- Vite
- CSS
- React Icons

### Backend
- FastAPI
- SQLAlchemy
- PostgreSQL
- LangGraph
- Groq API
- Pydantic
- Uvicorn

---

## Project Structure

```
HCP
│
├── frontend
│   ├── src
│   ├── public
│   ├── package.json
│   └── vite.config.js
│
└── backend
    ├── app
    │   ├── ai_agent.py
    │   ├── config.py
    │   ├── crud.py
    │   ├── database.py
    │   ├── langgraph_agent.py
    │   ├── main.py
    │   ├── models.py
    │   ├── routes.py
    │   └── schemas.py
    │
    ├── requirements.txt
    └── .env
```

---

## Architecture

```
User
   │
   ▼
React Frontend
   │
   ▼
FastAPI Backend
   │
   ▼
LangGraph
   │
   ▼
Groq LLM
   │
   ▼
Structured JSON
   │
   ▼
PostgreSQL Database
```

---

## AI Workflow

1. User enters interaction details in natural language.
2. Frontend sends the text to FastAPI.
3. LangGraph invokes the AI workflow.
4. Groq LLM extracts structured CRM information.
5. React automatically fills the form.
6. User saves the interaction.
7. Data is stored in PostgreSQL.

---

## API Endpoints

### AI

```
POST /generate-summary
```

Generates structured interaction details from natural language.

---

### Interaction APIs

```
POST /interactions
```

Create a new interaction.

```
GET /interactions
```

Retrieve all interactions.

```
PUT /interactions/{id}
```

Update an interaction.

```
DELETE /interactions/{id}
```

Delete an interaction.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/nithin838/ai-first-crm-hcp-module.git
```

---

### Backend Setup

```bash
cd backend
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/hcp_crm
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

Run backend

```bash
uvicorn app.main:app --reload
```

Backend

```
http://127.0.0.1:8000
```

Swagger

```
http://127.0.0.1:8000/docs
```

---

### Frontend Setup

```bash
cd frontend
```

Install packages

```bash
npm install
```

Run

```bash
npm run dev
```

Frontend

```
http://localhost:5173
```

---

## Database

PostgreSQL

Database Name

```
hcp_crm
```

ORM

```
SQLAlchemy
```

---

## LangGraph Tools

- Log Interaction
- Generate AI Summary
- View Interactions
- Update Interaction
- Delete Interaction

---

## Future Improvements

- Voice input
- Authentication
- Dashboard analytics
- Search and filtering
- Export interactions
- Reminder notifications

---

## Author

**Nithin S M**

BCA Student

AI & Full Stack Developer

---

## License

This project was developed as part of an AI-First CRM technical assignment.
