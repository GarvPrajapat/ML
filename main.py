from fastapi import FastAPI
from backend.routes.health_endpoints import router as health_router
from pathlib import Path
import streamlit as st

FRONTEND = Path(__file__).parent / 'frontend'

app = FastAPI()
app.include_router(health_router)

app.mount('/',st.App(FRONTEND / "app.py"))