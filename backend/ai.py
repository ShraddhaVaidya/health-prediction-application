import google.generativeai as genai

from backend.config import GEMINI_API_KEY

from backend.health_analyzer import analyze_health

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_health_prediction(
    glucose: float,
    haemoglobin: float,
    cholesterol: float
):
    findings = analyze_health(
        glucose,
        haemoglobin,
        cholesterol
    )
    prompt = f"""
    You are an AI healthcare assistant.

    Analyze the following blood test report.

    Blood Test Values:
    Glucose: {glucose} mg/dL
    Haemoglobin: {haemoglobin} g/dL
    Cholesterol: {cholesterol} mg/dL

    Preliminary Analysis:
    {chr(10).join("- " + item for item in findings)}

    Return the response in exactly this format:

    Observation:
    <One short paragraph>

    Risk:
    <One short paragraph>

    Recommendation:
    <One short paragraph>

    Disclaimer:
    This is an AI-generated health observation and not a medical diagnosis.

    Rules:
    - Plain text only.
    - No Markdown.
    - No ** symbols.
    - No bullet points.
    - Keep the total response under 80 words.
    - Do not diagnose diseases.
    """

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"AI service unavailable. {str(e)}"