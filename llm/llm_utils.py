from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()


model = ChatGroq(model = 'meta-llama/llama-4-scout-17b-16e-instruct', temperature = 0.3)


# 
TECH_QUESTION_PROMPT = PromptTemplate(
    template="""
You are conducting a technical screening interview.

Candidate tech stack:
{tech_stack}

Years of experience:
{experience}

Task:
Generate 4 to 5 technical interview questions.

Rules:
- Questions must be directly related to the tech stack, skills, frameworks
- Ask forty percent easy questions, forty percent moderate and twenty percent hard, all questions based on the tech stack, skills, frameworks of the candidate
- Include a mix of conceptual and practical questions
- Do NOT provide answers and do not show the level of question or type of question -> conceptual or practical
- Return only a numbered list of questions
""",
input_variables=["tech_stack", "experience"]
)


def generate_technical_questions(tech_stack: list, experience: int) -> list:
    response = model.invoke(
        TECH_QUESTION_PROMPT.format(
            tech_stack=", ".join(tech_stack),
            experience=experience
        )
    )

    questions = []
    for line in response.content.split("\n"):
        line = line.strip()

        # Skip empty lines
        if not line:
            continue

        # Skip headers or explanations
        if line.lower().startswith("here are"):
            continue

        # Remove numbering like "1. ", "2) "
        if line[0].isdigit():
            line = line.lstrip("0123456789). ")

        questions.append(line)

    return questions


