from fastapi import FastAPI, HTTPException, Header, status
from schemas import AuthRequest
from supabase_auth.errors import AuthApiError
from supabase_client import supabase
from fastapi import Depends
from auth import get_current_user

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
def protected_profile(user=Depends(get_current_user)):
    return {
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at
    }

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

@app.get("/protected/dashboard")
def dashboard(user=Depends(get_current_user)):
    return {
        "message": f"Welcome {user.email}",
        "dashboard": {
            "projects": 5,
            "tasks": 12
        }
    }

@app.post("/auth/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(user=Depends(get_current_user)):
    supabase.auth.sign_out()