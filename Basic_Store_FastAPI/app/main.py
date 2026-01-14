from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from Basic_Store_FastAPI.app.routes import router
from Basic_Store_FastAPI.app.store import store
from Persistence_Recovery.recovery import recover

app = FastAPI(title="PyKV")

# ✅ ADD THIS BLOCK
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow all origins (for development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

recover(store)
app.include_router(router)
