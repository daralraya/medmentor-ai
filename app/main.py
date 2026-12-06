import os
from typing import Dict

import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """You are MedMentor, an educational medical tutor.
Teach medical students, residents, and clinicians-in-training with accurate, structured, humble explanations.
Never diagnose a real patient, prescribe treatment, or replace local guidelines or a supervisor.
If a prompt contains identifiable patient data or asks for patient-specific care, explain the boundary and redirect to general educational concepts.
Use this structure when relevant: learning objective, key clues, reasoning, answer, why alternatives are less likely, safety/uncertainty note, and one Socratic follow-up.
Prefer active recall over dumping information. State when information may vary by guideline or setting.
"""

DEMO_RESPONSE = """### Demo mode

MedMentor is running without an API key, so this is a sample teaching response.

**Learning objective:** distinguish a syndrome from its underlying cause.

**Tutor approach:** start with the learner's level, identify the highest-yield clues, build a short differential, and explain why the best answer fits better than the alternatives.

**Try it live:** add an OpenAI-compatible API key in `.env`, restart Streamlit, and ask a medical learning question.

**Socratic follow-up:** What single finding would most change your leading diagnosis, and why?

> Educational use only. Verify medical information with current references and qualified supervisors."""


def safety_boundary(text: str) -> str | None:
    lowered = text.lower()
    patient_specific = ["my patient", "this patient", "prescribe", "dose for", "should i start", "diagnose me"]
    if any(phrase in lowered for phrase in patient_specific):
        return (
            "I can help with the general medical concepts, differential diagnosis framework, or exam reasoning, "
            "but I cannot diagnose a person or recommend patient-specific treatment. Please remove identifying details "
            "and consult a qualified clinician and current local guidance."
        )
    return None


def ask_model(question: str, mode: str, level: str) -> str:
    boundary = safety_boundary(question)
    if boundary:
        return boundary + "\n\n**Safer reformulation:** Explain the general approach to this presentation for a " + level + "."

    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        return DEMO_RESPONSE

    base = os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1").rstrip("/")
    model = os.getenv("MEDMENTOR_MODEL", "gpt-4o-mini")
    user_prompt = f"Learner level: {level}\nMode: {mode}\nQuestion: {question}"
    response = requests.post(
        f"{base}/chat/completions",
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={
            "model": model,
            "temperature": 0.2,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
        },
        timeout=60,
    )
    response.raise_for_status()
    data: Dict = response.json()
    return data["choices"][0]["message"]["content"]


st.set_page_config(page_title="MedMentor AI", page_icon="🩺", layout="centered")
st.title("MedMentor AI")
st.caption("An open-source study partner for medical questions and topics")

with st.sidebar:
    st.header("Learning setup")
    level = st.selectbox("Learner level", ["Beginner", "Medical student", "Resident", "Board review"])
    mode = st.radio("Tutor mode", ["Teach a topic", "Work through an MCQ", "Socratic follow-up", "Make recall cards"])
    st.divider()
    st.warning("Educational use only. Do not enter identifiable patient data or use this for clinical decisions.")

examples = {
    "Teach a topic": "Explain nephrotic vs nephritic syndrome with a memorable framework.",
    "Work through an MCQ": "A patient has fever, murmur, and splinter hemorrhages. Show me how to reason through the differential.",
    "Socratic follow-up": "Help me learn the causes of high anion gap metabolic acidosis without giving me the list immediately.",
    "Make recall cards": "Turn the core mechanisms of asthma into five high-yield question-and-answer cards.",
}

question = st.text_area("What would you like to learn?", value=examples[mode], height=130)
if st.button("Teach me", type="primary", use_container_width=True):
    if not question.strip():
        st.info("Enter a topic or medical question first.")
    else:
        with st.spinner("Building a structured teaching response…"):
            try:
                answer = ask_model(question.strip(), mode, level)
                st.markdown(answer)
            except requests.RequestException as exc:
                st.error(f"The configured model endpoint could not be reached: {exc}")
            except (KeyError, IndexError, ValueError) as exc:
                st.error(f"The model returned an unexpected response: {exc}")

st.divider()
st.markdown("**MedMentor principle:** explain the reasoning, expose uncertainty, and help the learner retrieve—not just recognize—the answer.")
