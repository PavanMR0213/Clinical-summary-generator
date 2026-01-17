<<<<<<< HEAD
## Clinical Summary Generator

### System Architecture
    ┌────────────┐
    │  Streamlit │
    │  Frontend  │
    └─────┬──────┘
          │  HTTP POST (patient_id)
          ▼
    ┌────────────┐
    │  FastAPI   │
    │  Backend   │
    └─────┬──────┘
          │
          ▼
    ┌────────────┐
    │ Data Layer │
    │ (CSV EHR)  │
    └─────┬──────┘
          │
          ▼
    ┌────────────┐
    │ LLM Layer  │
    │ OpenAI API │
    └────────────┘
### Architecture Explanation
    Frontend (Streamlit)
    Collects patient ID and displays generated summaries with citations.

    Backend (FastAPI)
    Orchestrates data retrieval, prompt construction, LLM calls, and error handling.

    Data Layer (CSV Files)
    Represents simplified relational EHR tables (diagnoses, vitals, medications, etc.).

    LLM Layer (OpenAI)
    Converts structured clinical data into a narrative summary.

### Project Structure
    clinical-summary-generator/
    │
    ├── data/
    │   ├── diagnoses.csv
    │   ├── medications.csv
    │   ├── vitals.csv
    │   ├── notes.csv
    │   ├── wounds.csv
    │   ├── oasis.csv
    │
    ├── backend/   
    │   ├── main.py          # FastAPI app
    │   ├── data_loader.py   # Data ingestion & filtering
    │   ├── llm.py           # Prompting & LLM logic
    │
    ├── app.py               # Streamlit UI
    ├── requirements.txt
    ├── README.md



### How to Run
1. Install dependencies:
   pip install -r requirements.txt
   pip install openai streamlit


2. Start backend:
   uvicorn backend.main:app --reload
   # If uvicorn is not recognized (Windows):
   C:/Users/username/AppData/Local/Microsoft/WindowsApps/python3.11.exe -m uvicorn backend.main:app --reload


3. Start frontend:
   streamlit run app.py
   # If uvicorn is not recognized (Windows):
   C:/Users/username/AppData/Local/Microsoft/WindowsApps/python3.11.exe -m streamlit run app.py

3. Using the Application
    1. Enter a valid Patient ID (e.g., 1001)
    2. Click Generate Summary
    3. The clinical summary will be displayed with:
        Diagnoses
        Vital sign trends
        Medications
        Wounds (if any)
        Functional status (OASIS)
        Source citations
        
### Description
Generates clinician-grade, evidence-based patient summaries from CSV EHR data using an LLM.

### Please find attached image
The screenshot below shows the application running successfully.
The clinical summary is not generated due to OpenAI API quota limitations, not due to a code or system error.
![alt text](image.png)
=======
# Clinical-summary-generator
>>>>>>> 66ca836a74f69a672abbf186285a9df67495ba1a
