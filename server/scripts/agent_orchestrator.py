import os
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROMA_DB_DIR = os.path.join(BASE_DIR, "chroma_db")

def init_groq_llm():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable is not set. Please set it before running:\n   set GROQ_API_KEY=your_key")
    
    # You can change model to llama-3.1-8b-instant for faster performance or mixtral-8x7b-32768
    return ChatGroq(model="llama-3.3-70b-versatile", groq_api_key=api_key, temperature=0.2)

def generate_agronomic_report(predicted_mm, feature_vector, user_query):
    """
    1. Translates the continuous ML logic and User Query to a semantic search query.
    2. Queries ChromaDB for the best crops.
    3. Synthesizes a final report utilizing the LLM.
    """
    print("[AGENTIC LAYER] Initializing Groq LLM and vector store connections...")
    llm = init_groq_llm()
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    if not os.path.exists(CHROMA_DB_DIR):
        raise FileNotFoundError(f"Chroma DB not found at {CHROMA_DB_DIR}. Run 'python scripts/vector_db_setup.py' first!")
        
    vectorstore = Chroma(persist_directory=CHROMA_DB_DIR, embedding_function=embeddings)
    
    # Extract scalar features for the prompt
    temp = feature_vector[0][1]
    humidity = feature_vector[0][2]
    
    # Simple explicit logic to classify rainfall for semantic querying
    # Adjust thresholds based on your domain assumptions
    if predicted_mm < 75:
        rainfall_cat = "low"
    elif predicted_mm < 200:
        rainfall_cat = "moderate"
    else:
        rainfall_cat = "high"
        
    search_query = f"{user_query}. Crop suitable for {rainfall_cat} rainfall requirement, Temperature {temp}°C."
    print(f"[AGENTIC LAYER] Querying Vector Database for: '{search_query}'")
    
    # Retrieve top 5 matching crops
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
    retrieved_docs = retriever.invoke(search_query)
    
    context_text = "\n\n".join([doc.page_content for doc in retrieved_docs])
    
    prompt = PromptTemplate(
        input_variables=["predicted_mm", "rainfall_cat", "temp", "humidity", "context", "user_query"],
        template="""
You are an expert Agronomist AI.
The predictive machine learning model has forecasted {predicted_mm:.1f} mm of rainfall for the upcoming month.
This is considered a '{rainfall_cat}' amount of rainfall requirement.
Current temperature is {temp}°C with {humidity}% humidity.
The user provided the following context/query about their location and mind:
"{user_query}"

Based on the environmental data, the user's specific query, and the expert crop database knowledge retrieved below:
---------------------
{context}
---------------------

Please write a cohesive, professional advisory report for a farmer. 
1. Address the user's specific situation and location directly based on their query.
2. Briefly summarize the continuous weather forecast.
3. Recommend the best 2-3 crops from the retrieved knowledge base that strictly match this climatic profile and their query.
4. Provide a brief justification or farming tip based on the context. Do not invent crops or details not present in the context.

Final Report:"""
    )
    
    # Use LangChain Expression Language (LCEL) chain
    chain = prompt | llm
    
    print("[AGENTIC LAYER] Synthesizing final advisory report using LangChain & Groq...\n")
    
    response = chain.invoke({
        "predicted_mm": predicted_mm,
        "rainfall_cat": rainfall_cat,
        "temp": temp,
        "humidity": humidity,
        "context": context_text,
        "user_query": user_query
    })
    
    return response.content
