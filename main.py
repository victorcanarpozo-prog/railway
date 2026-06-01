import os
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from schemas.responses import ExtractResponse, HealthResponse
from services.scraper import (
    DownloadError,
    ExtractionError,
    InvalidURLError,
    extract_main_content,
)

STATIC_DIR = Path(__file__).parent / "static"

app = FastAPI(
    title="Web Scraper API",
    description="Microservicio de extracción de contenido web con Trafilatura",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/", include_in_schema=False)
async def serve_frontend() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def healthcheck() -> HealthResponse:
    return HealthResponse(status="ok", service="web-scraper-api")


@app.get("/api/v1/extract", response_model=ExtractResponse, tags=["Scraping"])
async def extract(
    url: str = Query(..., min_length=1, description="URL pública a extraer (http/https)"),
) -> ExtractResponse:
    try:
        result = await run_in_threadpool(extract_main_content, url)
    except InvalidURLError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except DownloadError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except ExtractionError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="Error interno inesperado durante la extracción.",
        ) from exc

    return ExtractResponse(**result)


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
