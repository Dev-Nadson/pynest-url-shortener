from pydantic import BaseModel, Field
from .create_short_url_output_dto import UrlShortenerOutputDto


class ListShortUrlsOutputDto(BaseModel):
    urls: list[UrlShortenerOutputDto] = Field(
        default_factory=list,
        description="Lista de todas as URLs encurtadas cadastradas.",
    )
