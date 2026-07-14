from nest.core import Module, PyNestFactory
from .health.health_module import HealthModule
from .url_shortener.url_shortener_module import UrlShortenerModule


@Module(
    imports=[HealthModule, UrlShortenerModule],
)
class AppModule:
    pass


app = PyNestFactory.create(
    AppModule,
    title="PyNest URL Shortener",
    description="Encurtador de URLs simples construído com PyNest (projeto de estudo).",
    version="1.0.0",
    openapi_tags=[
        {
            "name": "URL Shortener",
            "description": "Criar, listar e redirecionar URLs encurtadas.",
        },
        {
            "name": "Health",
            "description": "Verificação de saúde e informações da aplicação.",
        },
    ],
    debug=True,
)

http_server = app.get_server()
