from fastapi import FastAPI, HTTPException, Header
from dotenv import load_dotenv
from supabase import create_client
from schemas import AuthRequest
from supabase_auth.errors import AuthApiError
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

@app.get("/public/info")
def public_info():
    return {
        "message": "Welcome stranger! This info is public."
    }


@app.get("/protected/profile")
def protected_profile(authorization: str = Header(None)):

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Access token required"
        )

    token = authorization.split(" ")[1]

    try:
        response = supabase.auth.get_user(token)

        return {
            "id": response.user.id,
            "email": response.user.email,
            "created_at": response.user.created_at
        }

    except AuthApiError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

@app.post("/auth/signup", status_code=201)
def signup(user: AuthRequest):

    if not user.email or not user.password:
        raise HTTPException(
            status_code=400,
            detail="Email and password are required"
        )

    try:
        response = supabase.auth.sign_up(
            {
                "email": user.email,
                "password": user.password,
            }
        )

        return response.user

    except AuthApiError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

@app.post("/auth/login")
def login(user: AuthRequest):

    if not user.email or not user.password:
        raise HTTPException(
            status_code=400,
            detail="Email and password are required"
        )

    try:
        response = supabase.auth.sign_in_with_password(
            {
                "email": user.email,
                "password": user.password
            }
        )

        return {
            "access_token": response.session.access_token,
            "refresh_token": response.session.refresh_token
        }

    except AuthApiError as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )