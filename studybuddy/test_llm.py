from studybuddy.llm import get_llm

# Create the language model
llm = get_llm()

# Send a question
reply = llm.invoke([
    ("system", "You are a patient teacher for absolute beginners."),
    ("human", "Explain what an LLM is in 3 short lines.")
])

print(reply.content)