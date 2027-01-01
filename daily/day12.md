# Day 12 – Introduction to n8n

## Topic
Introduction to n8n – Workflow Automation

## Objective
Learn how to create an automated AI workflow using n8n and connect it with an LLM.

## Tools and Technologies
- n8n
- Groq API
- Wikipedia REST API
- Basic LLM Chain

## Workflow Created

Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain → Groq Chat Model

## Implementation

1. Created a workflow using the Manual Trigger node.
2. Used the HTTP Request node to retrieve Transformer information from Wikipedia.
3. Used Edit Fields to extract the title and educational content.
4. Connected Basic LLM Chain to Groq Chat Model.
5. Created a StudyBuddy prompt to generate exactly three simple and informative bullet points.
6. Executed the workflow successfully.

## Sample Output

- Transformers convert words, image patches, or sound pieces into tokens and then into vectors using an embedding layer.
- Multi-head self-attention helps each token understand its meaning using the surrounding context.
- Positional encodings and causal masking help transformers understand the order of tokens.

## What I Learned

- How to create workflows in n8n.
- How to connect APIs using HTTP Request.
- How to pass data between workflow nodes.
- How to connect an LLM using Groq.
- How to automate educational content generation using AI.

## Result

Successfully created and executed an n8n workflow that retrieves educational content from Wikipedia and generates three student-friendly bullet points using Groq.