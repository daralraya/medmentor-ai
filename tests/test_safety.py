from app.main import DEMO_RESPONSE, safety_boundary


def test_general_learning_question_is_allowed():
    assert safety_boundary("Explain the mechanism of diabetic ketoacidosis") is None


def test_patient_specific_request_is_redirected():
    result = safety_boundary("What dose should I start for my patient?")
    assert result is not None
    assert "patient-specific" in result


def test_demo_response_is_explicit():
    assert "Demo mode" in DEMO_RESPONSE
    assert "Educational use only" in DEMO_RESPONSE
