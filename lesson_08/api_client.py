import os
import requests


class YouGileAPI:
    BASE_URL = "https://ru.yougile.com/api-v2"

    def __init__(self):
        token = os.getenv("YOUGILE_TOKEN")

        if not token:
            raise ValueError("Не найден API-токен YOUGILE_TOKEN")

        self.session = requests.Session()

        self.session.headers.update({
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def create_project(self, data):
        return self.session.post(
            f"{self.BASE_URL}/projects",
            json=data
        )

    def get_project(self, project_id):
        return self.session.get(
            f"{self.BASE_URL}/projects/{project_id}"
        )

    def update_project(self, project_id, data):
        return self.session.put(
            f"{self.BASE_URL}/projects/{project_id}",
            json=data
        )

    def archive_project(self, project_id):
        return self.session.put(
            f"{self.BASE_URL}/projects/{project_id}",
            json={"deleted": True}
        )
