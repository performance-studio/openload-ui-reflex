"""App info API client."""

import logging

from . import generated as transport
from ._base import BaseAPIClient
from ._generated import ui_data

logger = logging.getLogger(__name__)


class AppInfoAPIClient(BaseAPIClient):
    """Client for the /api/v1/app-info endpoint."""

    @classmethod
    def get_app_info(cls) -> dict:
        """Fetch app info / health metrics. Returns empty dict on error."""
        try:
            client = cls._get_client()
            base_url = cls._get_base_url()
            resp = client.get(f"{base_url}/api/v1/app-info")
            resp.raise_for_status()
            payload = transport.AppInfoResponse.model_validate(resp.json())
            return ui_data(payload)
        except Exception as exc:
            logger.warning("app-info fetch failed: %s", exc)
            return {}
