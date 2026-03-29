# Agri-Climate Intelligence Pipeline

![Pipeline Status](https://img.shields.io/badge/Status-Active-success)
![ML Model](https://img.shields.io/badge/Model-XGBoost%20Regressor-blue)
![GenAI](https://img.shields.io/badge/Agent-LangChain%20%7C%20RAG-orange)

An end-to-end Machine Learning and Generative AI (LLM) pipeline designed to bridge the gap between meteorological forecasting and actionable agronomic insights. 

By combining predictive rainfall modeling with an Agentic Retrieval-Augmented Generation (RAG) framework, this system not only forecasts monthly precipitation but acts as a virtual agronomist—translating raw climate data into specialized, localized crop recommendations.

---

## 🏗️ System Architecture 

The pipeline consists of five key layers that flow from raw meteorological data ingestion to final LLM synthesis:

1. **Data Ingestion & Feature Engineering Layer:** Real-time meteorological data (Temperature, Humidity, Pressure) is fetched via API. Time-series features (`lag_1`, `lag_2`, `rolling_mean`) are engineered using historical local data arrays to provide seasonal context.
2. **Predictive Modeling Layer (ML):** A trained Regressor consumes the engineered feature vector to forecast upcoming monthly precipitation (in mm).
3. **Agentic Orchestration Layer:** An LLM Agent acts as an agronomy translation layer. It interprets the continuous ML forecast (e.g., `120.5 mm` at `31.5°C`) and constructs a natural language constraint profile (e.g., "Warm, moderate-wet month suitable for deep-rooted crops").
4. **Knowledge Retrieval Layer (Agentic RAG):** The Agent queries a Vector Database containing highly specialized, unstructured crop guidelines, soil preparation documents, and expert farming insights, retrieving the top-K matching crops based on the environmental constraints.
5. **Generation & Output Layer:** The Agent synthesizes the ML forecast, retrieved empirical crop data, and agronomic best practices into a comprehensive advisory report.

### 📊 Architecture Diagram

```mermaid
graph TD
    subgraph Data Ingestion & Feature Engineering
        API[Weather API\nTemp, Humidity, Pressure]
        Hist[Historical Database\nLag & Rolling Features]
        FeatureStore[Feature Engineering Module\nAssembles Input Vector]
        API --> FeatureStore
        Hist --> FeatureStore
    end

    subgraph Predictive Modeling Layer
        Input[Model Features:\nMonth, Temp, Humidity, Pressure\nlag_1, lag_2, rolling_mean]
        MLModel[Machine Learning Regressor\nForecasts Rainfall in mm]
        FeatureStore --> Input
        Input --> MLModel
    end

    subgraph Agentic Orchestration & RAG
        Agent[LLM Agent / LangChain\nAgronomic Translation Layer]
        PromptSys[Prompt Engine\nConverts '120mm' -> 'Moderate Rain']
        VectorDB[(Vector Database\nUnstructured Crop/Soil Insights)]
        Retrieval[Semantic Similarity Search]
        
        MLModel -- "Predicted: 120.5 mm" --> PromptSys
        API -- "31.5°C, 78% RH" --> PromptSys
        PromptSys --> Agent
        Agent --> Retrieval
        Retrieval <--> VectorDB
    end

    subgraph Output Generation
        Synthesis[Final LLM Synthesis]
        Report[User Output:\nActionable Crop Recommendations\n& Farming Insights]
        
        Agent --> Synthesis
        Synthesis --> Report
    end

    classDef Data fill:#e1f5fe,stroke:#01579b,stroke-width:2px;
    classDef ML fill:#e8f5e9,stroke:#1b5e20,stroke-width:2px;
    classDef Agent fill:#fff3e0,stroke:#e65100,stroke-width:2px;
    classDef Storage fill:#f3e5f5,stroke:#4a148c,stroke-width:2px;

    class API,Hist,FeatureStore,Input Data;
    class MLModel ML;
    class Agent,PromptSys,Retrieval,Synthesis Agent;
    class VectorDB Storage;
```

---

## 🧠 Why This Architecture?

### 1. Integrating Time-Series and APIs
While weather changes daily, agricultural planning requires macro-level forecasting. By blending current API readings with `lag` and `rolling_mean` features, the ML model functions as a localized **Climate Heuristic Model**, anchoring current conditions with historical seasonal trends.

### 2. Bridging Continuous ML Outputs and NLP
A direct database query using `120.5 mm` is rigid and prone to failure (e.g., missing a crop that needs `121 mm`). By inserting an **LLM Agent**, the system dynamically categorizes and translates the continuous ML output into rich semantic queries.

### 3. Agentic RAG for Unstructured Agronomics
Traditional SQL databases are excellent for structured data (e.g., `Temp: 15-25°C`). However, real-world agronomy is complex and unstructured (e.g., *"Wheat in Vellore requires well-drained loamy soils but is vulnerable to leaf rust if humidity spikes"*). The **Vector Database** captures these nuanced, textual expert insights, allowing the Agent to recommend crops based on holistic environmental compatibility rather than rigid boolean filters.

---

## 🚀 Getting Started

*(Add instructions here on how to setup the environment, install `requirements.txt`, run the ML training pipeline, and launch the LangChain/RAG agent script)*

```bash
# Example setup
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run the pipeline
python run_pipeline.py
```
