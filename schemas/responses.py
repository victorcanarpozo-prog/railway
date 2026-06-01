from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str = Field(..., description="Estado operativo de la API")
    service: str = Field(..., description="Nombre del microservicio")


class ExtractResponse(BaseModel):
    url: str = Field(..., description="URL procesada")
    title: str | None = Field(None, description="Título de la página, si está disponible")
    content: str = Field(..., description="Contenido principal extraído en texto plano")
    text_length: int = Field(..., ge=0, description="Longitud del contenido extraído")
