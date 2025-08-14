# Simple Q&A GenAI Chatbot

This is a beginner-friendly project demonstrating how to build a simple question-answering chatbot using GenAI technologies, Streamlit, and LangChain. The chatbot uses Groq models and provides a web interface for users to ask questions and receive AI-generated answers.

## Features
- Streamlit web app for interactive Q&A
- Selectable Groq models (e.g., gemma2-9b-it, llama-3.1-8b-instant, openai/gpt-oss-20b)
- Adjustable response parameters (temperature, max tokens)
- Uses LangChain for prompt management and output parsing
- Environment variable support via `.env`

## Setup Instructions

1. **Clone the repository**
2. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```
3. **Configure environment variables**:
   - Create a `.env` file in the project root.
   - Add your API keys:
     ```env
     LANGCHAIN_API_KEY=your_langchain_api_key
     GROQ_API_KEY=your_groq_api_key
     ```
4. **Run the app**:
   ```powershell
   streamlit run app.py
   ```

## File Structure
- `app.py`: Main Streamlit app for the chatbot
- `requirements.txt`: Python dependencies

## How It Works
- The app loads API keys from `.env`.
- Users select a model and adjust response parameters in the sidebar.
- Enter a question in the main interface; the chatbot responds using the selected model.

## Learning Resources
- [LangChain Documentation](https://python.langchain.com/docs/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Groq API](https://groq.com/)

---
*This project is for learning and experimentation with GenAI and LangChain.*
