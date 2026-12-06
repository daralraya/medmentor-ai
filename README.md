# MedMentor AI

**An open-source AI study partner for medical students, residents, and clinicians-in-training.**

MedMentor turns a medical question into a structured learning conversation: it clarifies the learner’s level, teaches the core concept, explains why alternatives are wrong, asks a Socratic follow-up, and ends with a compact recall card. It is designed for learning—not diagnosis, prescribing, or patient-specific medical advice.

> **Status:** Early public MVP. The project is intentionally transparent about its stage: no fabricated download or user numbers. The first goal is to make a safe, useful foundation that educators and learners can test, fork, and improve.

## Why this exists

Medical learners often have access to information but not to an always-available tutor who can adapt explanations, expose reasoning, and turn mistakes into retrieval practice. MedMentor fills that gap with a lightweight, inspectable interface that can run with any OpenAI-compatible model endpoint.

## What it does

- **Teach mode:** explain a topic at beginner, clinical-student, resident, or board-review level.
- **Question mode:** walk through an MCQ using a structured approach: key clues, problem representation, differential, best answer, and distractors.
- **Socratic mode:** ask one follow-up at a time instead of immediately revealing the answer.
- **Recall cards:** convert the session into high-yield flashcards.
- **Safety layer:** refuses patient-specific diagnosis and treatment requests, and repeatedly labels uncertainty and verification needs.
- **Open architecture:** model endpoint and model name are configurable; no vendor lock-in.

## Quick start

```bash
git clone https://github.com/daralraya/medmentor-ai.git
cd medmentor-ai
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Add an OpenAI-compatible API key and endpoint to .env
streamlit run app/main.py
```

Open the local URL shown by Streamlit. Without an API key, the app still runs in **demo mode** with a clearly labeled sample response.

## Configuration

| Variable | Purpose | Default |
|---|---|---|
| `OPENAI_API_KEY` | API key for the selected compatible endpoint | empty/demo mode |
| `OPENAI_API_BASE` | Chat completions endpoint base URL | `https://api.openai.com/v1` |
| `MEDMENTOR_MODEL` | Model used for tutoring | `gpt-4o-mini` |

## Responsible-use boundaries

MedMentor is an educational prototype. It must not be used as the sole basis for patient care, emergency decisions, diagnosis, prescribing, or interpretation of protected health information. Do not enter identifiable patient data. Learners should verify content against current local guidelines, textbooks, and qualified supervisors.

The prompt and safety checks are versioned in the repository so educators can review and improve them. This is not a medical device and has not been clinically validated.

## Roadmap

1. Add educator-authored question packs with citations and versioning.
2. Add spaced-repetition scheduling and learner progress export.
3. Add answer-quality evaluation with a small, transparent benchmark.
4. Add retrieval from institution-approved references rather than relying only on model memory.
5. Run structured usability testing with medical students and residents.

## Reach and impact — application-ready answer

MedMentor is being launched as a public, forkable project rather than a closed demo. At this early stage, the honest measurable reach is the open GitHub repository itself and the reusable implementation: students can run it locally, educators can inspect the prompts, and developers can adapt it to an approved model endpoint. It addresses a clear ecosystem gap—adaptive, reasoning-focused tutoring between static question banks and one-size-fits-all chat—and is designed to grow through public issues, pull requests, educator question packs, and usage telemetry that is opt-in and privacy-preserving. We will report repository stars, forks, contributors, releases, classroom pilots, and anonymized study-session counts as they become available instead of inventing numbers.

## How the subscription will be used — application-ready answer

The subscription will be used to improve MedMentor’s tutoring quality and reach: evaluate explanations across a curated set of medical learning objectives, generate and review educator question packs, test Socratic teaching prompts, and support longer context for guideline-linked learning sessions. We will keep the project open source, publish the evaluation rubric and safety decisions, and use the model to assist—not replace—qualified educators. Higher-quality reasoning and lower-cost experimentation would let us move from an early MVP to structured pilots with medical students and residents while preserving the project’s core commitments: no patient data, no clinical decision-making, transparent limitations, and reproducible learning workflows.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions are especially welcome for question design, medical education feedback, accessibility, evaluation, and safety review.

## License

MIT. See [LICENSE](LICENSE).
