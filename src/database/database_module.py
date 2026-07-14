from nest.core import Module
from .database_service import TinyDBService


@Module(
    providers=[TinyDBService],
    exports=[TinyDBService],
)
class DatabaseModule:
    pass
