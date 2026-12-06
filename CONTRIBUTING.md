# Contributing to MedMentor AI

Thank you for helping make medical learning more structured and safer.

## Good first contributions

- Improve explanations without adding unsupported clinical claims.
- Add educator-reviewed examples and question packs.
- Improve accessibility, mobile layout, or localization.
- Add tests for prompt boundaries and demo behavior.
- Suggest evaluation criteria for clarity, reasoning, uncertainty, and educational value.

## Medical-content standard

Contributions must be educational, cite or name the relevant reference when making guideline-sensitive claims, and avoid patient-specific diagnosis or treatment. Do not include real patient data, even in examples.

## Development

```bash
pip install -r requirements.txt
pytest -q
streamlit run app/main.py
```

Please describe what changed, how it was tested, and whether a qualified medical educator reviewed the content.
