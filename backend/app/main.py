from fastapi import FastAPI

from backend.app.api.routes import router
from backend.app.core.security_kernel import DISCLAIMER

app = FastAPI(
    title="YASHFEEN",
    version="0.1.0",
    description=DISCLAIMER,
)
app.include_router(router, prefix="/api/v1")
