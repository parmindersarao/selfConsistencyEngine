import os
import json
import asyncio
from typing import List
from openai import AsyncOpenAI
from dotenv import load_dotenv

from models.schemas import SelfConsistencyResponse
from core.prompts import SYSTEM_PROMPT

# Load environment variables
load_dotenv()
client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

async def fetch_single_path(query: str, temperature: float = 0.7) -> SelfConsistencyResponse:
    """
    Executes a single async call to the LLM, enforcing JSON using OpenAI Structured Outputs.
    """
    # Use the `.beta.chat.completions.parse` endpoint.
    # This natively accepts Pydantic models and guarantees compliance.
    response = await client.beta.chat.completions.parse(
        model="gpt-4o-mini", 
        temperature=temperature,
        response_format=SelfConsistencyResponse, # Pass the Pydantic class directly here!
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": query}
        ]
    )
    
    # The SDK automatically parses the JSON and returns the validated Pydantic object
    return response.choices[0].message.parsed

async def generate_reasoning_paths(query: str, n_samples: int) -> List[SelfConsistencyResponse]:
    """
    Fires off N concurrent requests to the LLM and awaits them all simultaneously.
    """
    # Create a list of async tasks
    tasks = [fetch_single_path(query) for _ in range(n_samples)]
    
    # asyncio.gather runs them concurrently and returns a list of results
    results = await asyncio.gather(*tasks)
    return list(results)