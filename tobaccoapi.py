from fastapi import FastAPI
import requests

app = FastAPI()

FDA_URL = "https://api.fda.gov/tobacco/problem.json?count=tobacco_products.exact"

@app.get("/")
def root():
    return {"message": "My Tobacco API is running"}

@app.get("/tobacco-summary")
def get_tobacco_summary():
    response = requests.get(FDA_URL)
    
    if response.status_code != 200:
        return {"error": "Failed to fetch data from FDA"}

    data = response.json()

    # Return simplified structure
    return {
        "total_results": len(data.get("results", [])),
        "data": data.get("results", [])
    }