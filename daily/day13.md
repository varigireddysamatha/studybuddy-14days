# Day 13 – Building an AI Agent Using n8n

**Date:** 02/01/2027

## Objective
To build an autonomous AI Agent using n8n with a Chat Trigger, Chat Model, Simple Memory, and external tools.

## Concepts Learned
1. Difference between Basic LLM Chain and AI Agent.
2. AI Agent architecture and tool calling.
3. Chat Model integration using Groq.
4. Simple Memory for maintaining conversation context.
5. Wikipedia Tool for retrieving information.
6. Calculator Tool for mathematical operations.
7. System Message customization.
8. Inspecting AI Agent execution logs.

## Implementation

Created StudyBuddy AI Agent using n8n.

### Connected Components
- Chat Trigger
- AI Agent
- Groq Chat Model
- Simple Memory
- Wikipedia Tool
- Calculator Tool

## Testing

### Test 1: Topic Introduction
**Input:** Hi! Today I am studying attention mechanisms.

**Result:** StudyBuddy acknowledged the topic.

### Test 2: Wikipedia Tool
**Input:** Who introduced the Transformer paper and when?

**Result:** Retrieved information about the authors and publication year of the Transformer paper.

### Test 3: Calculator Tool
**Input:** If an attention matrix is 512 by 512, how many cells is that?

**Result:** 262,144 cells.

### Test 4: Simple Memory
**Input:** What topic did I say I am studying today?

**Result:** StudyBuddy remembered the topic: Attention mechanisms.

## Learning Outcome

Learned how AI Agents select and use tools based on user questions.

Understood how memory maintains conversation context and how external tools extend an AI Agent's capabilities.

## Project Version
StudyBuddy v0.3