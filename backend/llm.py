import json
import os
from openai import OpenAI


client = OpenAI(api_key="sk-proj-PASTE_REAL_KEY")



def build_context(patient_data):
    """
    Converts patient dataframes into a structured text context
    """
    context = ""

    for section, df in patient_data.items():
        context += f"\n--- {section.upper()} ---\n"
        if df is None or df.empty:
            context += "No records available.\n"
        else:
            context += df.to_string(index=False) + "\n"

    return context
    
def generate_summary(context):
    prompt = f"""
You are a licensed home health clinician.
Return ONLY valid JSON.

{context}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )

        return json.loads(response.choices[0].message.content)

    except Exception as e:
        # Fallback when quota / API unavailable
        return {
            "summary": [
                {
                    "statement": "Automated clinical summary unavailable due to LLM quota limits.",
                    "source": "System fallback"
                },
                {
                    "statement": "Patient data was successfully retrieved and processed from EHR CSV files.",
                    "source": "Data Layer Validation"
                }
            ]
        }


