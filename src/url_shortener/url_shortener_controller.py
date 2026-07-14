from nest.core import Controller, Get, Post
from fastapi.responses import RedirectResponse
from .url_shortener_service import UrlShortenerService
from .dtos.create_short_url_input_dto import UrlShortenerInputDto
from .dtos.create_short_url_output_dto import UrlShortenerOutputDto
from .dtos.list_short_urls_output_dto import ListShortUrlsOutputDto


@Controller("/short", tag="URL Shortener")
class UrlShortenerController:
    def __init__(self, service: UrlShortenerService):
        self.service = service

    @Get(
        "/",
        response_model=ListShortUrlsOutputDto,
        summary="Listar URLs encurtadas",
        description="Retorna todas as URLs encurtadas já cadastradas.",
    )
    def list_short_urls(self):
        return self.service.list_short_urls()

    @Post(
        "/",
        response_model=UrlShortenerOutputDto,
        status_code=201,
        summary="Criar URL encurtada",
        description="Recebe uma URL original e gera um código curto que redireciona para ela.",
    )
    def create_short_url(self, dto: UrlShortenerInputDto):
        return self.service.create_short_url(dto)

    @Get(
        "/{code}",
        status_code=302,
        response_class=RedirectResponse,
        summary="Redirecionar pelo código",
        description="Redireciona para a URL original associada ao código informado.",
        responses={
            302: {"description": "Redireciona para a URL original."},
            404: {"description": "Código não encontrado."},
        },
    )
    def redirect(self, code: str):
        original_url = self.service.get_original_url(code)
        return RedirectResponse(url=original_url, status_code=302)
