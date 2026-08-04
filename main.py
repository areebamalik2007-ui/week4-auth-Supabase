from fastapi import FastAPI
from dotenv import load_dotenv
from supabase import create_client
import os

# Load environment variables
load_dotenv()

# Read credentials from .env
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Create Supabase client
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Create FastAPI app
app = FastAPI()


@app.get("/")
def root():
    return {
        "message": "Server running and connected to Supabase"
    }