import requests


class YougileProjectsPage:
    """PageObject для REST API Yougile, раздел «Проекты»."""

    def __init__(
        self,
        base_url: str,
        api_key: str,
        session: requests.Session | None = None,
    ):
        self.base_url = base_url.rstrip("/")
        self.session = session or requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        })

    def _url(self, path: str) -> str:
        return f"{self.base_url}{path}"

    def create_project(self, payload: dict) -> requests.Response:
        return self.session.post(
            self._url("/projects"), json=payload, timeout=15
        )

    def update_project(
        self, project_id: str, payload: dict
    ) -> requests.Response:
        return self.session.put(
            self._url(f"/projects/{project_id}"),
            json=payload,
            timeout=15,
        )

    def get_project(self, project_id: str) -> requests.Response:
        return self.session.get(
            self._url(f"/projects/{project_id}"), timeout=15
        )

    def delete_project(self, project_id: str) -> requests.Response:
        return self.session.delete(
            self._url(f"/projects/{project_id}"), timeout=15
        )
