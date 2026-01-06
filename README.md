# Retail Insights Assistant 🛍️🤖

An agentic AI–based conversational analytics assistant for retail data that orchestrates multiple AI agents to translate natural language questions into SQL, execute analytical queries, and deliver explainable insights.

This project demonstrates:
- Natural language → SQL translation
- Agent-based orchestration
- Interactive analytics using DuckDB
- Dataset summarization with LLMs

---

## ✨ Features

- 📁 Upload retail sales CSV files
- 💬 Ask natural language questions (e.g., *Which SKU has the highest sales?*)
- 🧠 Automatic intent parsing and SQL generation
- 🗄️ In-memory analytics using DuckDB
- 🔍 Debug mode showing intent, SQL, and results
- 📊 Dataset-level executive summary generation
- 🧩 Modular agent-based architecture
- 🔐 Environment-based configuration

---

## 🏗️ High-Level System Architecture

```

User Question
↓
Intent Extraction Agent
↓
SQL Planner Agent
↓
DuckDB Query Execution
↓
Result Interpretation (LLM)
↓
User-Friendly Answer + Debug Info

````
---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/retail-insights-assistant.git
cd retail-insights-assistant
````

---

### 2️⃣ Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it:

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure Environment Variables

Create a `.env` file using the template:

```bash
cp .env.example .env
```

Edit `.env` and add:

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

> Any OpenAI-compatible chat model can be used.

---

### 5️⃣ Run the Application

```bash
streamlit run app.py
```

The app will be available at:

```
http://localhost:8501
```

---

## 🧪 How to Use

1. Upload a retail sales CSV file
2. Preview inferred schema and sample rows
3. Choose a mode:

   * **Conversational Q&A**
   * **Summarization**
4. Ask questions like:

   * *Which SKU has the highest sales?*
   * *Which customer purchased the most units?*
   * *What is the average rate by month?*
5. Expand **Debug View** to inspect:

   * Parsed intent
   * Generated SQL
   * Returned rows

---
---

## 🖼️ Application Screenshots

### 1️⃣ Application Startup
![App Startup](screenshots/app_startup.png)

### 2️⃣ Sidebar & CSV Upload
![Sidebar Upload](screenshots/app_sidebar.png)

### 3️⃣ Dataset Preview (First 20 Rows)
![Dataset Preview](screenshots/app_dataset_preview.png)

### 4️⃣ Automatic Column Type Detection
![Column Detection](screenshots/app_dataset_column_detection.png)

### 5️⃣ Conversational Q&A
![Conversation](screenshots/app_conversation.png)

### 6️⃣ Conversational Response with Intent & SQL Debug
![Conversation Debug](screenshots/app_conversation_response_intent.png)

### 7️⃣ Dataset Summarization Mode
![Summarization](screenshots/app_summarization.png)
---

## 📁 Repository Structure

```
.
├── agents/          # Intent, SQL, summarization agents
├── graph/           # Agent orchestration flow
├── prompts/         # Prompt templates
├── screenshots/     # Application screenshots
├── app.py           # Streamlit application
├── requirements.txt
├── .env.example
└── README.md
```

## 👋 Author

Built by **Amirthakatesh N**
Feel free to reach out for questions or discussions.


