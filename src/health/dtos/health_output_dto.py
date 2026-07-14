from pydantic import BaseModel, Field
from datetime import datetime


class HealthOutputDTO(BaseModel):
    app_name: str = Field(
        ...,
        description="Nome da aplicação.",
        examples=["HealthCheck"],
    )
    app_version: str = Field(
        ...,
        description="Versão atual da aplicação.",
        examples=["1.0.0"],
    )
    timestamp: datetime = Field(
        ...,
        description="Data e hora em que a aplicação foi inicializada.",
        examples=["2026-07-14T10:30:00.000000"],
    )
