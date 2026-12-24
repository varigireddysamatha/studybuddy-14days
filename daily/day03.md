# Day 3 – Open and Closed Models

**Date:** 23 December 2026  
**Project:** StudyBuddy – AI-Powered Learning Assistant

## 1. What I Learned

Today, I explored different types of Large Language Models (LLMs), compared cloud-based and locally running models, and implemented provider switching in my StudyBuddy project.

Key concepts learned:

- Difference between open-weight and closed models.
- Difference between cloud-based and local LLM execution.
- Running LLMs locally using Ollama.
- Using Groq to access cloud-hosted models.
- LangChain integrations for different model providers.
- Switching between LLM providers using environment variables.

## 2. Open-Weight vs Closed Models

### Open-Weight Models

Open-weight models provide access to their trained model weights, allowing developers to download and run them in supported environments.

Examples:
- Llama
- Gemma
- Mistral
- GPT-OSS

### Closed Models

Closed models do not publicly provide their complete trained model weights. Users generally access them through APIs or hosted services.

Examples:
- OpenAI GPT models
- Google Gemini
- Anthropic Claude

## 3. Groq Cloud vs Ollama Local

### Groq Cloud

Groq provides cloud-based LLM inference. Models are accessed through an API, and the processing happens on remote infrastructure.

### Ollama Local

Ollama allows developers to download and run supported LLMs locally on their computers.

| Feature | Groq Cloud | Ollama Local |
|---|---|---|
| Execution | Cloud | Local computer |
| Internet | Required for API access | Required for initial downloads; local inference can work offline |
| API Key | Required | Not required for local models |
| Privacy | Prompts are sent to the cloud provider | Prompts can remain on the local machine |
| Speed | Depends on model and network | Depends on local hardware and model size |

## 4. LangChain Ecosystem

I learned about the following components:

- **LangChain Core:** Provides the fundamental interfaces and components.
- **LangChain:** Helps build applications using language models.
- **Integration Packages:** Connect LangChain with providers such as Groq and Ollama.
- **LangGraph:** Helps build stateful and multi-step agent workflows.
- **LangSmith:** Supports debugging, tracing, and evaluating LLM applications.

## 5. Models Compared

I selected three models and tested them using the same three prompts.

| Model | Provider | Execution |
|---|---|---|
| GPT-OSS 120B | Groq | Cloud |
| GPT-OSS 20B | Groq | Cloud |
| Llama 3.2 | Ollama | Local |

### Prompts Used

1. What is Generative AI? Explain in simple words with an example.
2. Explain Python loops with a simple example.
3. What is the difference between a list and a tuple in Python?

## 6. Experiment Results

### Response Time Comparison

| Model | Prompt 1 | Prompt 2 | Prompt 3 | Average |
|---|---:|---:|---:|---:|
| GPT-OSS 120B | 1.42 sec | 1.57 sec | 1.68 sec | 1.56 sec |
| GPT-OSS 20B | 0.89 sec | 1.56 sec | 1.45 sec | 1.30 sec |
| Llama 3.2 | 28.46 sec | 41.73 sec | 26.79 sec | 32.33 sec |

### Answer Quality Evaluation

Quality scores are based on my assessment of answer correctness, clarity, and usefulness.

| Model | Quality Score |
|---|---:|
| GPT-OSS 120B | 5/5 |
| GPT-OSS 20B | 5/5 |
| Llama 3.2 | 5/5 |

### Observations

- GPT-OSS 20B achieved the lowest average response time in my experiments.
- GPT-OSS 120B also generated detailed and understandable answers.
- Llama 3.2 successfully answered all three prompts locally.
- Ollama took longer on my computer compared with the Groq cloud models.
- Response times may vary depending on hardware, network conditions, and model availability.

## 7. StudyBuddy Implementation – Provider Switching

I implemented provider switching in `studybuddy/llm.py` using LangChain integration packages.

The implementation supports:

- Groq using `ChatGroq`
- Ollama using `ChatOllama`

The selected provider is controlled through the `LLM_PROVIDER` environment variable.

Example `.env` configuration:

```env
GROQ_API_KEY=your_groq_api_key
LLM_PROVIDER=groq
```

To use Ollama:

```env
LLM_PROVIDER=ollama
```

### Testing

I tested both configurations using:

```powershell
python -m studybuddy.test_llm
```

Results:

| Provider Setting | Selected Model | Result |
|---|---|---|
| `LLM_PROVIDER=groq` | GPT-OSS 120B | Successful |
| `LLM_PROVIDER=ollama` | Llama 3.2 | Successful |

Both providers generated responses successfully without changing the application code.

## 8. Key Takeaways

- Open-weight and closed models have different access and usage approaches.
- Groq provides cloud-based inference, while Ollama supports local model execution.
- LangChain makes it easier to integrate different model providers.
- Model performance should be evaluated using both response time and answer quality.
- Provider switching makes StudyBuddy more flexible.

**Day 3 successfully completed!**