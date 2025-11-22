from pydantic import BaseModel, Field
from typing import List

# User Request Schema
class UserRequestSchema(BaseModel):
    number_of_questions: int = Field(description="Number of questions that user want to design")
    levels: List[str] = Field(description="Levels of questions that user want to design",
                              default=["Easy", "Medium", "Hard"])
    source: str = Field(description="Source(book's name) of questions that user want to design")
    additional_info: str = Field(description="Additional information of questions that user want to design")
    language: str = Field(description="Language of questions that user want to design")


# Source Schema
class SourceSchema(BaseModel):
    name: str = Field(description="Name of source")
    path: str = Field(description="Path of source")

# Question Choice Schema
class QuestionChoiceSchema(BaseModel):
    id: int = Field(description="ID of question choice")
    value: str = Field(description="Value of question choice")

# Question Schema
class QuestionSchema(BaseModel):
    id: int = Field(description="ID of question")
    question: str = Field(description="Question text")
    choices: List[QuestionChoiceSchema] = Field(description="List of choices of questions")
    correct_answer: QuestionChoiceSchema = Field(description="Correct answer of question")
    description: str = Field(description="Explanatory response letter of question")
    page_number: int = Field(description="Page number of question in source")
    source: str = Field(description="Source of question")
    difficulty_level: str = Field(description="Difficulty level of question")
