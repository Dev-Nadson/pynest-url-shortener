from nest.core import Module
from .url_shortener_controller import UrlShortenerController
from .url_shortener_service import UrlShortenerService
from ..common.utils import UtilsService
from ..database.database_module import DatabaseModule


@Module(
    imports=[DatabaseModule],
    controllers=[UrlShortenerController],
    providers=[UrlShortenerService, UtilsService],
)
class UrlShortenerModule:
    pass
