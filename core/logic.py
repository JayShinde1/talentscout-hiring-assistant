import os
import json
from datetime import datetime
from pydantic import ValidationError
from core.schema import CandidateProfile, TechnicalScreening
from llm.llm_utils import generate_technical_questions
from config.exit_words import EXIT_KEYWORDS


def save_result_to_file(result: dict) -> str:
    os.makedirs("outputs", exist_ok=True)
    filename = f"screening_result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    filepath = os.path.join("outputs", filename)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    return filepath



def handle_input(stage: str, user_input: str, state: dict):
    user_input = user_input.strip()

    if user_input.lower() in EXIT_KEYWORDS:
        return "Thank you for your time. Goodbye!", "END", state

    if stage == "GREETING":
        return "What is your full name?", "NAME", state

    if stage == "NAME":
        state["full_name"] = user_input
        return "What is your email address?", "EMAIL", state

    if stage == "EMAIL":
        try:
            CandidateProfile(
                full_name=state.get("full_name", "temp"),
                email=user_input,
                phone="9876543210",
                years_of_experience=0,
                location="temp",)
            state["email"] = user_input
            return "What is your 10-digit phone number?", "PHONE", state
        except ValidationError:
            return "Invalid email address. Please re-enter.", "EMAIL", state


    if stage == "PHONE":
        try:
            CandidateProfile(
                full_name=state.get("full_name", "temp"),
                email=state.get("email", "temp@email.com"),
                phone=user_input,
                years_of_experience=0,
                location="temp",
            )
            state["phone"] = user_input
            return "How many years of experience do you have?", "EXPERIENCE", state
        except ValidationError:
            return "Invalid phone number. Please enter a 10-digit number.", "PHONE", state


    if stage == "EXPERIENCE":
        try:
            years = int(user_input)
            if not 0 <= years <= 50:
                raise ValueError
            state["years_of_experience"] = years
            return "What is your current location?", "LOCATION", state
        except ValueError:
            return "Please enter a valid number (0-50).", "EXPERIENCE", state


    if stage == "LOCATION":
        state["location"] = user_input
        return "Please list your tech stack (comma-separated).", "TECH_STACK", state


    if stage == "TECH_STACK":
        tech_stack = [t.strip() for t in user_input.split(",") if t.strip()]
        if not tech_stack:
            return "Tech stack cannot be empty. Please try again.", "TECH_STACK", state
        profile = CandidateProfile(
            full_name=state["full_name"],
            email=state["email"],
            phone=state["phone"],
            years_of_experience=state["years_of_experience"],
            location=state["location"],
        )
        questions = generate_technical_questions(
            tech_stack, profile.years_of_experience
        )
        state.update({
            "tech_stack": tech_stack,
            "questions": questions,
            "answers": [],
            "current_q_index": 0,
            "saved": False,
            "result": {
                "candidate_profile": profile.model_dump(),
                "technical_screening": {},
            }
        })
        return (
            f"Technical Question 1 of {len(questions)}:\n{questions[0]}",
            "TECH_QA",
            state,
        )



    if stage == "TECH_QA":
        state["answers"].append(user_input)
        state["current_q_index"] += 1
        idx = state["current_q_index"]
        if idx < len(state["questions"]):
            return (
                f"Technical Question {idx + 1} of {len(state['questions'])}:\n"
                f"{state['questions'][idx]}",
                "TECH_QA",
                state,
            )

        screening = TechnicalScreening(
            tech_stack=state["tech_stack"],
            technical_questions={"General": state["questions"]},
            technical_answers={"General": state["answers"]},
        )
        state["result"]["technical_screening"] = screening.model_dump()

        if not state["saved"]:
            save_result_to_file(state["result"])
            state["saved"] = True
        return (
            "Thank you for completing the interview. Your responses have been saved.",
            "END",
            state,
        )

    return "Thank you for your time.", "END", state
