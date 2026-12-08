from sonrai.core.client import Client
from sonrai.core.errors import UnexpectedResponseError
from .parse import parse_dataset

class ClientCSO(Client):
    base_url = "https://ws.cso.ie/public/api.restful/"
    _CUBE = "PxStat.Data.Cube_API."

    # Retrieve a dataset from the CSO with a given Table Codes 
    def fetch_table(self, code: str, language: str = "en") -> list[dict]:
        doc = self.get_data(f"{self._CUBE}ReadDataset/{code}/JSON-stat/2.0/{language}")
        return parse_dataset(doc)

    # Search the collection of CSO Table Codes
    def get_table_code(self, text: str) -> list[dict]:
        t = text.lower()
        return [c for c in self.collection()
                if t in c["label"].lower() or t in c["code"].lower()]

    # Retrieve all the Table Codes from the CSO database
    def get_all_table_codes(self, since: str = "2000-01-01", language: str = "en") -> list[dict]:
        doc = self.get_data(f"{self._CUBE}ReadCollection/{since}/{language}")
        doc = doc.get("data", doc)
        try:
            items = doc["link"]["item"]
            return [{"code": i["extension"]["matrix"], "label": i["label"],"updated": i.get("updated")} for i in items]
        except (KeyError, TypeError) as e:
            raise UnexpectedResponseError("Unexpected collection shape") from e