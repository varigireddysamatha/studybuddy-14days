# Day 7 – StudyBuddy Web App Using Streamlit

## Objective

Build a web-based version of StudyBuddy using Streamlit and integrate the learning features developed in previous days.

## Concepts Learned

- Streamlit basics
- `st.chat_input()`
- `st.chat_message()`
- `st.session_state`
- Sidebar navigation
- Managing chat history
- Integrating LangChain with Streamlit
- Protecting API keys using environment variables

## Application Features

StudyBuddy provides three interactive learning modes.

### 1. Chat Mode
- Allows users to ask questions.
- Uses an LLM to generate responses.
- Maintains conversation history using session state.

### 2. Explain Mode
- Explains programming topics in simple language.
- Allows users to select their learning level.
- Generates three important revision points.

### 3. Flashcards Mode
- Generates five AI-powered flashcards.
- Displays questions and answers using expandable sections.
- Helps students revise programming concepts.

## Technologies Used

- Python
- Streamlit
- LangChain
- Groq LLM
- Ollama
- Pydantic
- Rich

## Implementation

Created `app.py` to integrate the existing StudyBuddy components into a web application.

Used Streamlit session state to maintain chat messages and generated learning content during the session.

Added a sidebar to switch between Chat, Explain and Flashcards modes.

## Outcome

Successfully developed and tested the StudyBuddy web application with all three learning modes working correctly.

The application provides an interactive interface for learning Python and DSA.

## Key Learning

Learned how to convert an AI assistant built with LangChain into an interactive web application using Streamlit.