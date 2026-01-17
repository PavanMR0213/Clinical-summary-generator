from fastapi import FastAPI
from pydantic import BaseModel
from backend.data_loader import DataLoader
from backend.llm import build_context, generate_summary


app = FastAPI()
data_loader = DataLoader()

class SummaryRequest(BaseModel):
    patient_id: str

@app.post("/generate_summary")
def generate_clinical_summary(request: SummaryRequest):
    try:
        patient_data = data_loader.get_patient_data(request.patient_id)
        context = build_context(patient_data)
        summary = generate_summary(context)
        return summary
    except Exception as e:
        return {
            "summary": [
                {
                    "statement": "Clinical summary generation failed.",
                    "source": str(e)
                }
            ]
        }

