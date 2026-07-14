from pydantic import BaseModel, Field


class UrlShortenerInputDto(BaseModel):
    original_url: str = Field(
        ...,
        description="URL original (longa) que será encurtada.",
        examples=["https://exemplo.com/uma-pagina-bem-longa"],
    )
