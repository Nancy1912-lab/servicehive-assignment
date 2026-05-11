# AutoStream AI Agent

## Project Overview
This project is a conversational AI agent built for the ServiceHive Machine Learning Internship Assignment.

The AI agent helps users:
- Ask about pricing and plans
- Retrieve product information
- Detect high-intent users
- Collect lead details
- Execute mock lead capture

The fictional SaaS company used is AutoStream.

---

## Technologies Used
- Python
- Streamlit
- LangChain
- Gemini API
- JSON Knowledge Base

---

## Features
- Intent Detection
- RAG-based Knowledge Retrieval
- Session Memory
- Lead Capture Workflow
- Conversational Chat UI

---

## How to Run

### Step 1
Clone repository

```bash
git clone YOUR_GITHUB_LINK

### Step 2
Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3
Run application

```bash
streamlit run app.py
```

---

## Architecture Explanation

This project uses a conversational workflow architecture where the chatbot identifies user intent and responds accordingly.

Intent detection is used to classify whether the user is asking a general question, product inquiry, or showing high purchase intent.

A lightweight RAG approach is implemented using a local JSON knowledge base that stores pricing and policy information. The chatbot retrieves relevant information based on user queries.

Session state management is handled using Streamlit session_state, which allows the chatbot to retain memory across multiple conversation turns.

The lead capture workflow ensures that the mock API is only triggered after collecting all required fields:
- Name
- Email
- Creator Platform

This architecture is simple, scalable, and suitable for real-world conversational AI workflows.

---

## WhatsApp Integration (Webhook Approach)

This chatbot can be integrated with WhatsApp using the WhatsApp Business API and webhooks.

Workflow:
1. User sends message on WhatsApp
2. Webhook receives message
3. Backend forwards message to AI agent
4. AI generates response
5. Backend sends response back to WhatsApp user

Frameworks like FastAPI or Flask can be used to create the webhook server.

---

## Demo

The demo video demonstrates:
- Pricing inquiry
- Intent detection
- Lead collection
- Successful lead capture