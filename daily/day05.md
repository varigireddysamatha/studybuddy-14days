# Day 5 – Structured Output: Flashcards and Quizzes

## Objective
Learn how to generate structured educational content using Pydantic models and LangChain's `with_structured_output()`.

## Concepts Learned

1. Structured output – returning data in a fixed format instead of free-form text.
2. Pydantic – defining data models and validating generated data.
3. Field descriptions – explaining the purpose of each field.
4. Validation – checking required fields, option counts and answer matching.
5. `with_structured_output()` – generating responses that follow a defined schema.

## Implementation

### 1. Flashcard Generation
- Created `Flashcard` and `FlashcardSet` models.
- Generated five flashcards for a given topic.
- Displayed questions and answers using Rich panels.

### 2. Quiz Generation
- Created `QuizQuestion` and `QuizSet` models.
- Generated three multiple-choice questions.
- Each question contains four distinct options.
- The correct answer must match one of the options.
- Python calculates the correct option index automatically.

### 3. Quiz Application
- Displayed questions and four answer choices.
- Accepted user input from 1 to 4.
- Checked answers and displayed explanations.
- Calculated the final score and percentage.

## Testing Results

Test topic: Python Functions

| Test | Result |
|---|---|
| Flashcards generated | 5 |
| Quiz questions generated | 3 |
| Correct answers | 3 |
| Incorrect answers | 0 |
| Final score | 3/3 |
| Percentage | 100% |

## Challenges Faced

- Initially, the AI generated incorrect answer indexes.
- Some answer options were unnecessarily long.
- Some questions were ambiguous or factually incorrect.
- Improved the schema by matching the correct answer text with an option and calculating its index using Python.

## Key Takeaway

Structured output makes AI responses easier to validate and use in applications. However, schema validation alone cannot guarantee factual accuracy, so generated educational content must also be reviewed.

## Files Created or Updated

- `studybuddy/schemas.py`
- `studybuddy/chains.py`
- `studybuddy/day05.py`
- `daily/day05.md`