# StudyBuddy – AI-Powered Learning Assistant

StudyBuddy is an AI-powered learning assistant designed to help students understand Python and Data Structures and Algorithms (DSA) through interactive learning.

## Features

StudyBuddy provides three learning modes:

### 1. Chat Mode
- Interact with StudyBuddy using natural language.
- Ask questions about Python, DSA and programming concepts.
- Maintains conversation history during the session.

### 2. Explain Mode
- Get simple explanations of programming topics.
- Choose your learning level.
- Receive three important revision points.

### 3. Flashcards Mode
- Generate five AI-powered flashcards for a selected topic.
- Review questions and answers using expandable cards.

## Application Screenshot

![StudyBuddy Web App](screenshots/studybuddy-v0.1.png)

## Technologies Used

- Python
- LangChain
- Streamlit
- Groq LLM
- Ollama
- Pydantic
- Rich

## Project Structure

text
studybuddy-14days/
│
├── app.py
├── studybuddy/
│   ├── llm.py
│   ├── chains.py
│   ├── schemas.py
│   └── chat.py
│
├── daily/
│   ├── day01.md
│   ├── day02.md
│   ├── day03.md
│   ├── day04.md
│   ├── day05.md
│   ├── day06.md
│   └── day07.md
│
├── data/
│   └── README.md
│
├── screenshots/
│   └── studybuddy-v0.1.png
│
├── requirements.txt
├── .env.example
└── .gitignore

## Installation and Setup

### 1. Clone the repository

bash
git clone https://github.com/varigireddysamatha/studybuddy-14days.git
cd studybuddy-14days


### 2. Create a virtual environment

bash
python -m venv .venv


### 3. Activate the environment

Windows:

bash
.venv\Scripts\activate


### 4. Install dependencies

bash
pip install -r requirements.txt

### 5. Configure API key

Create a `.env` file using `.env.example` as a reference and add your API key.

Never upload your actual `.env` file or API key to GitHub.

### 6. Run the application
bash
streamlit run app.py


The application will open in your browser.

## Learning Journey

This project is part of the **#14DaysOfAIAgents** challenge.

Each day's learning and implementation details are documented in the `daily/` folder.

## Author

**Varigireddy Samatha**  
CSE (Data Science)  
Rajeev Gandhi Memorial College of Engineering and Technology