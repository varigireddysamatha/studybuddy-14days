from pydantic import BaseModel, Field, ConfigDict, field_validator, model_validator, computed_field


class Flashcard(BaseModel):
    model_config = ConfigDict(extra="forbid")

    question: str = Field(
        description="A clear educational question."
    )

    answer: str = Field(
        description="A factually correct and concise answer."
    )


class FlashcardSet(BaseModel):
    model_config = ConfigDict(extra="forbid")

    topic: str = Field(
        description="The educational topic."
    )

    cards: list[Flashcard] = Field(
        description="Exactly five accurate flashcards.",
        min_length=5,
        max_length=5
    )


class QuizQuestion(BaseModel):
    model_config = ConfigDict(extra="forbid")

    question: str = Field(
        description="A clear, specific educational multiple-choice question."
    )

    options: list[str] = Field(
        description="Exactly four short answer options. Use terms or short phrases, not complete sentences.",
        min_length=4,
        max_length=4
    )

    correct_answer: str = Field(
        description="The exact text of the correct answer. It must match one of the four options exactly."
    )

    explanation: str = Field(
        description="A short explanation of why the correct answer is correct."
    )

    @field_validator("options")
    @classmethod
    def validate_options(cls, options):
        cleaned = [option.strip().casefold() for option in options]

        if any(not option.strip() for option in options):
            raise ValueError("Options cannot be empty.")

        if len(set(cleaned)) != 4:
            raise ValueError("All four options must be different.")

        return options

    @model_validator(mode="after")
    def validate_correct_answer(self):
        matches = [
            option for option in self.options
            if option.strip().casefold() == self.correct_answer.strip().casefold()
        ]

        if len(matches) != 1:
            raise ValueError(
                "The correct answer must exactly match one of the four options."
            )

        return self

    @computed_field
    @property
    def correct_index(self) -> int:
        for index, option in enumerate(self.options):
            if option.strip().casefold() == self.correct_answer.strip().casefold():
                return index

        raise ValueError("Correct answer not found.")


class QuizSet(BaseModel):
    model_config = ConfigDict(extra="forbid")

    topic: str = Field(
        description="The educational topic."
    )

    questions: list[QuizQuestion] = Field(
        description="Exactly three accurate multiple-choice questions.",
        min_length=3,
        max_length=3
    )