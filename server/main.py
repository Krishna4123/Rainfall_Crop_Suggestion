import os
import sys
from dotenv import load_dotenv

load_dotenv()

# Ensure the server directory is in the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from scripts.data_pipeline import get_ml_input_vector
from scripts.ml_predict import get_rainfall_prediction
from scripts.agent_orchestrator import generate_agronomic_report

app = FastAPI(title="Agri-Climate Intelligence API")

# Configure CORS so the Next.js frontend can connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, this should be the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ForecastRequest(BaseModel):
    user_query: str = ""

class ForecastResponse(BaseModel):
    predicted_mm: float
    report: str
    temperature: float
    humidity: float

@app.get("/")
def read_root():
    return {"message": "Welcome to the Agri-Climate API. Endpoints: POST /api/forecast"}

@app.post("/api/forecast", response_model=ForecastResponse)
def get_forecast(request: ForecastRequest):
    """ Runs the complete pipeline and returns JSON response """
    try:
        # Step 1: Data Ingestion
        input_vector = get_ml_input_vector()
        
        # Step 2: ML Prediction
        predicted_mm = get_rainfall_prediction(input_vector)
        
        # Step 3 & 4: Agentic RAG and Synthesis
        report = generate_agronomic_report(predicted_mm, input_vector, request.user_query)
        
        # Getting scalar values from the vector for the frontend response
        temp = float(input_vector[0][1])
        humidity = float(input_vector[0][2])

        return ForecastResponse(
            predicted_mm=float(predicted_mm),
            report=report,
            temperature=temp,
            humidity=humidity
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    # Make sure to run the chroma setup first and set the Groq API Key
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
