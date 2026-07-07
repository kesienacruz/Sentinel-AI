import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_llm_explanation(row):
    prompt = f"""
    You are a cybersecurity analyst.

   Analyze this network activity:

    Duration: {row['duration']}
    Protocol: {row['protocol']}
    Service: {row['service']}
    Source Bytes: {row['src_bytes']}
    Destination Bytes: {row['dst_bytes']}
    Failed Logins: {row['failed_logins']}
    Login Hour: {row['login_hour']}
    Prediction: {row['prediction']}
    Risk Level: {row['risk_level']}

    Provide:
    1. Simple explanation
    2. Possible threat type
    3. Recommended action

    Keep it brief and professional.
    """

    response = client.models.generate_content(
    model = "gemini-2.5-flash",
    contents = prompt
    )

    return response.text


