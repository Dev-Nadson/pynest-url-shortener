from pydantic import BaseModel, Field


class UrlShortenerOutputDto(BaseModel):
    original_url: str = Field(
        ...,
        description="URL original que foi encurtada.",
        examples=["https://exemplo.com/uma-pagina-bem-longa"],
    )
    short_url: str = Field(
        ...,
        description="URL curta gerada, que redireciona para a original.",
        examples=["http://localhost:8000/short/a1b2c3"],
    )
