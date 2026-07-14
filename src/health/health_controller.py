from nest.core import Controller, Get
from .health_service import HealthService
from .dtos.health_output_dto import HealthOutputDTO

@Controller("/", tag="Health")
class HealthController:
    def __init__(self, service: HealthService):
        self.service = service

    @Get(
        "/",
        summary="Informações da aplicação",
        response_model=HealthOutputDTO,
        description="Retorna nome, versão e horário de inicialização da aplicação.",
    )
    def get_app_info(self):
        return self.service.get_app_info()
