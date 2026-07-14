from nest.core import Injectable
from nanoid import generate


@Injectable
class UtilsService:
    def __init__(self):
        pass

    def generate_short_url(self) -> str:
        return generate("1234567890abcdef", 6)
