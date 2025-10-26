
from fastapi import FastAPI
import pandas as pd
import uvicorn
from fastapi.responses import HTMLResponse

app = FastAPI()

SHEET_URL = "https://docs.google.com/spreadsheets/d/1CdYgRWZzOKTrqsK6CRQGeHIa5pYJk9mI2g64t4oNeXk/export?format=csv"

@app.get("/")
def home():
    return {"message": "FastAPI يعمل على Replit ✅"}

@app.get("/data")
def get_data():
    df = pd.read_csv(SHEET_URL)
    return df.to_dict(orient="records")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():
    with open("dashboard.html", "r", encoding="utf-8") as f:
        return f.read()


