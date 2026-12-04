# 🛠️ AI IT Helpdesk Assistant

**An AI-powered IT Helpdesk System built with Python, Streamlit, LangChain and Google Gemini.**

## 📌 Overview

The AI IT Helpdesk Assistant is an intelligent support application designed to help employees resolve common IT-related issues through a conversational interface.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from an IT support knowledge base and generate contextual responses using Google Gemini.

The application also provides employee authentication, persistent chat history and ticket management capabilities through a SQLite database.

## ✨ Features

- **Employee Authentication:** Employee registration and login with password hashing.
- **AI-Powered Chatbot:** Conversational IT support powered by Google Gemini.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant information from a custom IT support knowledge base.
- **Vector Search:** Uses ChromaDB and Hugging Face embeddings for semantic retrieval.
- **Persistent Chat History:** Stores conversation history using SQLite.
- **Ticket Management:** Allows employees to track their IT support tickets.
- **Employee Dashboard:** Provides an interface for employees to access support features.
- **Streamlit Interface:** Interactive web application with separate pages for login, dashboard, chat and tickets.

## 🧰 Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | Google Gemini |
| LLM Framework | LangChain |
| Prompt Management | LangChain Prompt Templates |
| Processing Pipeline | LangChain Expression Language (LCEL) |
| Output Parsing | StrOutputParser |
| RAG | LangChain Retrievers |
| Vector Database | ChromaDB |
| Embeddings | Hugging Face |
| Database | SQLite |
| Authentication | bcrypt |
| Environment Configuration | python-dotenv |

## 🏗️ Application Architecture

The application follows a modular architecture that separates the user interface, AI processing, authentication and database operations.

```text
Employee
   |
   v
Streamlit Application
   |
   v
Authentication
   |
   v
AI Chat Interface
   |
   v
Chatbot Service
   |
   +----------------------+
   |                      |
   v                      v
LangChain              ChromaDB
   |                      |
   v                      v
Google Gemini       Knowledge Base
   |
   v
AI-Generated Response
   |
   v
Chat History (SQLite)

Ticket Management
   |
   v
SQLite Database
```

## 📂 Project Structure

```text
langchain_helpdesk/
│
├── app.py
├── .env
├── requirements.txt
│
├── auth/
│   └── authentication.py
│
├── core/
│   └── ticket_manager.py
│
├── services/
│   └── chatbot_service.py
│
├── pages/
│   ├── login.py
│   ├── dashboard.py
│   ├── chat.py
│   └── tickets.py
│
├── knowledge_base/
│   └── it_support.txt
│
├── employees.db
│
└── README.md
```

*Note: The structure above is a representative overview. Adjust filenames and folders to match the actual repository before publishing.*

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd langchain_helpdesk
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

Obtain your API key through Google AI Studio.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## 🔐 Configuration

Keep API keys and other private configuration values in your local `.env` file.

Do not commit `.env`, database files containing personal information, or other sensitive credentials to GitHub.

## 🚀 Future Enhancements

The following improvements are planned:

- Integrate LangGraph for stateful AI workflow orchestration.
- Implement actual LLM tool calling for ticket creation, status updates and closure.
- Add human-in-the-loop approval for important actions.
- Introduce structured outputs for predictable AI responses.
- Improve conversation context management.
- Develop a FastAPI backend.
- Containerise the application using Docker.
- Add AI response evaluation and workflow monitoring.

## 🎯 Learning Objectives

This project explores practical applications of:

- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- Prompt Engineering
- Vector Databases and Semantic Search
- LangChain and LCEL
- Conversational AI
- Database Integration
- Python Application Development

## 👨‍💻 Project Status

**Currently under development.**

The project is being progressively enhanced with more advanced AI capabilities and workflow orchestration.

---

**Built with Python, LangChain, Google Gemini and Streamlit.**