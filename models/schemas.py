from pydantic import BaseModel, Field

class SelfConsistencyResponse(BaseModel):
    """
    Defines the exact JSON structure we expect from the LLM.
    Separating 'reasoning' from 'final_answer' is the cornerstone of Chain-of-Thought.
    """
    reasoning: str = Field(
        description="Step-by-step logical deduction to solve the problem."
    )
    final_answer: str = Field(
        description="The definitive, concise final answer (e.g., a number, a specific entity). Keep it extremely brief."
    )