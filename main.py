from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai
from fastapi.middleware.cors import CORSMiddleware

from dotenv import load_dotenv
import os


app = FastAPI()

# Define the exact frontend domains allowed to access this API
origins = [
    "http://localhost:5173",      # Local React development
    "http://127.0.0.1:3000",
]



load_dotenv()


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,            # Allows traffic from specific domains
    allow_credentials=True,           # Allows cookies, auth headers, or SSL certs
    allow_methods=["GET", "POST", "PUT", "DELETE"],  # Restricts allowed HTTP actions
    allow_headers=["Content-Type", "Authorization"], # Restricts allowed request headers
)

genai.configure(api_key=os.getenv("Api_key"))
model = genai.GenerativeModel("gemini-2.5-flash")

class Prompt(BaseModel):
    prompt: str


@app.post("/generate")
def generate_response(prompt:Prompt):
    response = model.generate_content(prompt.prompt)
    return {"response": response.text}
