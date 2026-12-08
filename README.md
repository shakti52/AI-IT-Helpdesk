# 🛠️ AI IT Helpdesk Assistant

An AI-powered IT Helpdesk Assistant built using **Python, LangChain, Google Gemini, ChromaDB, and Streamlit**.

The application uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from an IT support knowledge base and generate context-aware answers to employee queries.

It also provides employee authentication, persistent chat history, ticket management, and an interactive dashboard.

---

## ✨ Features

- **AI-Powered IT Support:** Answers IT-related questions using Google Gemini.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant information from an IT support knowledge base before generating responses.
- **Semantic Search:** Uses Hugging Face embeddings and ChromaDB to find relevant documents.
- **LangChain Integration:** Uses LangChain prompts, chains, retrievers, and output parsers to build the LLM application.
- **Conversational Context:** Maintains chat history to support follow-up questions.
- **Employee Authentication:** Provides employee registration and login with password hashing.
- **Ticket Management:** Allows employees to create and track IT support tickets.
- **Employee Dashboard:** Provides access to support features through a Streamlit interface.

---

## 📸 Application Screenshots

### Login Page
<img width="1591" height="719" alt="AdobeExpressPhotos_9e7878e0af8d4eb5ada0b6e16f35ddcb_CopyEdited" src="https://github.com/user-attachments/assets/ef5ed3e7-5d94-4a24-a53b-0b5b354a82fd" />


### AI Chat Interface
<img width="1599" height="718" alt="image" src="https://github.com/user-attachments/assets/457d3605-e709-4337-88f9-787e310dfc47" />



### Employee Dashboard
<img width="1597" height="724" alt="image" src="https://github.com/user-attachments/assets/24e0786a-1634-45a4-a1dd-5b0815c9e325" />



### Ticket Management
<img width="1587" height="723" alt="image" src="https://github.com/user-attachments/assets/68d19eb9-abe2-4bc3-b0e6-ddda2121df62" />


## 🧰 Tech Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | Google Gemini |
| LLM Framework | LangChain |
| Prompt Management | LangChain Prompt Templates |
| Chain Composition | LangChain Expression Language (LCEL) |
| Output Parsing | StrOutputParser |
| Retrieval | LangChain Retrievers |
| Vector Database | ChromaDB |
| Embeddings | Hugging Face |
| Chat History | SQLite |
| Authentication | bcrypt |
| Environment Variables | python-dotenv |

---

## 🏗️ Architecture

The application follows a modular architecture that separates the user interface, authentication, AI processing, retrieval, and database operations.

```text
                  Employee
                     |
                     v
              Streamlit UI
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
                     v
                LangChain
                     |
          +----------+----------+
          |                     |
          v                     v
    RAG Retrieval          Chat History
          |                     |
          v                     v
      ChromaDB                SQLite
          |
          v
    Knowledge Base
          |
          v
   Retrieved Context
          |
          v
     Prompt Template
          |
          v
     Google Gemini
          |
          v
    Generated Answer
          |
          v
      User Response
```

---

## 🧠 How RAG Works in This Project

The application uses Retrieval-Augmented Generation to provide answers grounded in the IT support knowledge base.

### RAG workflow

**1. Knowledge Base**

IT support information is maintained in the knowledge base.

**2. Embeddings**

Hugging Face embedding models convert text into numerical vector representations.

**3. Vector Storage**

ChromaDB stores the document embeddings and supports semantic similarity search.

**4. User Query**

An employee submits an IT-related question through the chat interface.

**5. Document Retrieval**

The LangChain retriever searches ChromaDB for relevant information related to the user's query.

**6. Prompt Construction**

The retrieved information is added to a prompt along with the user's question.

**7. Response Generation**

Google Gemini uses the provided context to generate a relevant response.

```text
User Question
      |
      v
LangChain Retriever
      |
      v
ChromaDB Similarity Search
      |
      v
Relevant Documents
      |
      v
Prompt Template
      |
      v
Google Gemini
      |
      v
Contextual Answer
```

---

## 📂 Project Structure

```text
AI-IT-Helpdesk/
│
├── auth/
│
├── config/
│
├── core/
│
├── knowledge_base/
│
├── rag/
│   └── retriever.py
│
├── services/
│   └── chatbot_service.py
│
├── ui/
│
├── app.py
├── main.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---



## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shakti52/AI-IT-Helpdesk.git

cd AI-IT-Helpdesk
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=your_google_api_key
```

Obtain your API key through [Google AI Studio](https://aistudio.google.com/).

Keep your API key private. Never commit your `.env` file to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

---

## 🎯 Learning Objectives

This project demonstrates practical implementation of:

- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- LangChain fundamentals
- LangChain Expression Language (LCEL)
- Prompt engineering
- Text embeddings
- Vector databases
- Semantic search and document retrieval
- Conversational AI
- LLM integration with Python applications

---

## 🚀 Future Improvements

Potential improvements focused on LangChain and RAG:

- Improve document chunking and chunk overlap.
- Experiment with different retrieval strategies, including MMR.
- Add metadata filtering to improve document retrieval.
- Introduce reranking for more relevant search results.
- Display retrieved source documents alongside generated answers.
- Evaluate retrieval quality and answer accuracy using a test dataset.
- Improve handling of follow-up questions and conversational context.
- Explore hybrid search combining keyword and semantic retrieval.

---

## 📌 Project Scope

The primary objective of this project is to demonstrate practical use of **LangChain and Retrieval-Augmented Generation** in an IT support application.

The project combines LLM integration, document retrieval, vector search, and conversational AI with a simple user-facing interface.

---

## 👨‍💻 Project Status

**Currently under development.**

Built with Python, LangChain, Google Gemini, ChromaDB, and Streamlit.
