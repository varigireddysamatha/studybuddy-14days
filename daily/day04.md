# Day 4 – Prompt Templates and Your First Chain

## What I Learned

Today, I learned how to create reusable prompt templates and connect them with language models using LangChain Expression Language (LCEL).

### 1. Prompt Templates

Prompt templates allow us to create reusable prompts with placeholders such as `{topic}` and `{level}`.

Instead of writing a new prompt every time, we can provide different values dynamically.

### 2. LCEL – LangChain Expression Language

LCEL allows us to connect different components using the pipe (`|`) operator.

Example:

`prompt | model | StrOutputParser()`

- Prompt: Creates the input for the model.
- Model: Generates the response.
- StrOutputParser: Converts the AI message into plain text.

### 3. Workflows vs Agents

A workflow follows predefined steps decided by the developer, whereas an agent can decide which actions or tools to use based on the task.

### 4. What I Built

I created two chains in `studybuddy/chains.py`.

**Explain Chain**
- Accepts a topic and learner level.
- Generates a simple explanation.
- Uses a reusable prompt template.

**Study Chain**
- Takes the generated explanation.
- Converts it into three revision points.
- Uses a second prompt template.

### 5. Batch Processing

I used the `.batch()` method to process three topics:

1. Python Functions
2. Python Lists
3. Python Dictionaries

The chain generated revision points for all three topics.

### 6. Rich Terminal Output

I used the Rich library to improve the terminal presentation with:
- Panels
- Headings
- Borders
- Markdown formatting
- Success messages
![alt text](image.png)
![alt text](image-1.png)

### Key Takeaway

Today, I learned how to connect multiple LLM components into a reusable workflow using prompt templates and LCEL. I also understood how batch processing can handle multiple inputs efficiently.