from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.config.settings import settings

def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.VERSION,
        description="ML-powered FastAPI service for classifying invoice and expense descriptions into business expense categories using NLP techniques.",
        docs_url="/docs",
        redoc_url="/redoc"
    )

    # Set up CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    app.include_router(router)

    # Root redirect to docs
    @app.get("/", include_in_schema=False)
    def root():
        return RedirectResponse(url="/docs")

    return app

app = create_app()
