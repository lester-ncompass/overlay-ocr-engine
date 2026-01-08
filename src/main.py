import asyncio
import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.v1.api_router import api_v1_router
from src.core.config import config
from src.core.exceptions import add_exception_handlers
from src.utils.logging import setup_logging

# --- Setup Logging ---
log_level = getattr(config, "LOG_LEVEL", "INFO")
setup_logging(log_level=log_level)
logger = logging.getLogger(__name__)  # This logger will be used by the middleware too
# ---------------------


# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     """
#     Lifespan context manager for FastAPI.
#     """
#     pass


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["*"] for dev only
    allow_credentials=True,
    allow_methods=["*"],  # or ["POST", "OPTIONS"]
    allow_headers=["*"],
)


# Load BiRefNet model at startup
@app.on_event("startup")
def _startup():
    logger.info("Setting up semaphore")
    # Semaphore for concurrency control
    app.state.SEMAPHORE = asyncio.Semaphore(
        3
    )  # High concurrency for parallel processing


app.include_router(api_v1_router, prefix="/v1")

# Add exception handlers
add_exception_handlers(app)


@app.get("/")
async def root():
    return {"message": "Hello World"}
