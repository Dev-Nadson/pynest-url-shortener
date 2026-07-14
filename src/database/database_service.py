from pathlib import Path
from nest.core import Injectable
from tinydb import TinyDB, Query

DB_PATH = Path(__file__).parent / "db.json"


@Injectable
class TinyDBService:
    def __init__(self):
        self.db = TinyDB(DB_PATH)
        self.query = Query()
