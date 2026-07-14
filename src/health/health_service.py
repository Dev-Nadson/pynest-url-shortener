from nest.core import Injectable
from datetime import datetime


@Injectable
class HealthService:
    def __init__(self):
        self.app_name = "HealthCheck"
        self.app_version = "1.0.0"
        self.timestamp = datetime.now()

    def get_app_info(self):
        return {
            "app_name": self.app_name,
            "app_version": self.app_version,
            "timestamp": self.timestamp,
        }
