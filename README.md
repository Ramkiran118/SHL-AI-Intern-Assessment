# SHL AI Intern Assignment

## Run Locally

### Install dependencies
pip install -r requirements.txt

### Add API Key
Rename `.env.example` to `.env` and add your Gemini API key.

### Run Server
uvicorn app.main:app --reload

## Endpoints

### Health
GET /health

### Chat
POST /chat