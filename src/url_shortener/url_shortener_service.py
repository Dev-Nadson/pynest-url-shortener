from nest.core import Injectable
from fastapi import HTTPException
from ..database.database_service import TinyDBService
from ..common.utils import UtilsService
from .dtos.list_short_urls_output_dto import ListShortUrlsOutputDto
from .dtos.create_short_url_input_dto import UrlShortenerInputDto
from .dtos.create_short_url_output_dto import UrlShortenerOutputDto


@Injectable
class UrlShortenerService:
    def __init__(self, TinyDBService: TinyDBService, UtilsService: UtilsService):
        self.TinyDBService = TinyDBService
        self.UtilsService = UtilsService

    def list_short_urls(self) -> ListShortUrlsOutputDto:
        records = self.TinyDBService.db.all()
        return ListShortUrlsOutputDto(urls=records)

    def create_short_url(self, dto: UrlShortenerInputDto) -> UrlShortenerOutputDto:
        url_code = self.UtilsService.generate_short_url()
        record = {
            "code": url_code,
            "original_url": dto.original_url,
            "short_url": f"http://localhost:8000/short/{url_code}",
        }
        self.TinyDBService.db.insert(record)
        return UrlShortenerOutputDto(**record)

    def get_original_url(self, code: str) -> str:
        record = self.TinyDBService.db.get(self.TinyDBService.query.code == code)
        if record is None:
            raise HTTPException(status_code=404, detail="Short URL not found")

        return record["original_url"]
