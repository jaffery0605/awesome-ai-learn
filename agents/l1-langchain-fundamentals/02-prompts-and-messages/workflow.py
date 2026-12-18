"""Assignment 02: Prompts and Messages. Complete the TODOs."""
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate

INCIDENTS = [
    {"incident_description": "Unable to login after resetting my password.", "experience_level": "beginner", "max_steps": 3},
    {"incident_description": "A payment transaction timed out, but the customer may have been charged.", "experience_level": "experienced", "max_steps": 4},
    {"incident_description": "The application returns APP-504 intermittently.", "experience_level": "beginner", "max_steps": 3},
]


def initialize_model():
    """TODO: Reuse Assignment 01 configuration; load shared .env and initialize ChatOpenAI."""
    raise NotImplementedError


def create_basic_prompt(incident_description: str) -> str:
    """TODO: Return a string with role, incident and troubleshooting instructions."""
    raise NotImplementedError


def create_messages(incident_description: str) -> list:
    """TODO: Return system and human messages using README instructions."""
    raise NotImplementedError


def create_string_template() -> PromptTemplate:
    """TODO: Create a template with incident_description, experience_level and max_steps."""
    raise NotImplementedError


def create_chat_template() -> ChatPromptTemplate:
    """TODO: Create system and human message templates with the same three variables."""
    raise NotImplementedError


def generate_zero_shot_response(model, incident: dict):
    """TODO: Render the chat template, invoke the model and return the response."""
    raise NotImplementedError


def create_few_shot_template() -> ChatPromptTemplate:
    """TODO: Include the two example human/AI message pairs from README before actual input."""
    raise NotImplementedError


def generate_few_shot_response(model, incident: dict):
    """TODO: Render the few-shot template, invoke the model and return the response."""
    raise NotImplementedError


def main():
    """TODO: Demonstrate basic prompt, messages, both templates and both prompting strategies.
    Inspect rendered prompts, compare responses and token usage; complete README experiments.
    Handle invocation failures without exposing credentials.
    """
    raise NotImplementedError


if __name__ == "__main__":
    main()
