"""Prepare data (datasets) API client."""

import logging

import httpx

from pydantic import ValidationError

from ...shared.models import (
    DatasetEntity,
    MutationResponse,
    PreviewResponse,
    RowsResponse,
)
from ...shared.models.prepare_data import DatasetModel
from . import generated as transport
from ._base import BaseAPIClient
from ._generated import ui_data, validate_list

logger = logging.getLogger(__name__)


class PrepareDataAPIClient(BaseAPIClient):
    """Client for the prepare-data (datasets) API."""

    @classmethod
    def list_datasets(cls, **filters) -> list[DatasetEntity]:
        """Get list of datasets. Returns empty list on error."""
        try:
            client = cls._get_client()
            base_url = cls._get_base_url()
            response = client.get(f"{base_url}/api/v1/datasets", params=filters)
            response.raise_for_status()
            payload = validate_list(transport.DatasetListItem, response.json())
            return [DatasetEntity.model_validate(ui_data(item)) for item in payload]
        except (httpx.HTTPError, ValidationError) as exc:
            logger.warning("list_datasets failed: %s", exc)
            return []

    @classmethod
    def get_dataset(cls, dataset_id: str) -> DatasetModel | None:
        """Get a specific dataset with full config (routes, extractors, etc). Returns None on error."""
        try:
            client = cls._get_client()
            base_url = cls._get_base_url()
            response = client.get(f"{base_url}/api/v1/datasets/{dataset_id}")
            response.raise_for_status()
            payload = transport.Dataset.model_validate(response.json())
            return DatasetModel.model_validate(ui_data(payload))
        except (httpx.HTTPError, ValidationError) as exc:
            logger.warning("get_dataset(%s) failed: %s", dataset_id, exc)
            return None

    @classmethod
    def create_dataset(cls, payload: dict) -> MutationResponse:
        """Create a new dataset."""
        try:
            client = cls._get_client()
            base_url = cls._get_base_url()
            response = client.post(
                f"{base_url}/api/v1/datasets",
                json=payload,
            )
            response.raise_for_status()
            payload = transport.Dataset.model_validate(response.json())
            return MutationResponse(ok=True, data=ui_data(payload))
        except httpx.HTTPStatusError as exc:
            response = exc.response
            return MutationResponse(
                ok=False,
                status_code=response.status_code if response else None,
                error=response.text if response else str(exc),
            )
        except (httpx.HTTPError, ValidationError) as exc:
            return MutationResponse(ok=False, error=str(exc))

    @classmethod
    def update_dataset(cls, dataset_id: str, payload: dict) -> MutationResponse:
        """Update an existing dataset."""
        try:
            client = cls._get_client()
            base_url = cls._get_base_url()
            response = client.put(
                f"{base_url}/api/v1/datasets/{dataset_id}",
                json=payload,
            )
            response.raise_for_status()
            payload = transport.Dataset.model_validate(response.json())
            return MutationResponse(ok=True, data=ui_data(payload))
        except httpx.HTTPStatusError as exc:
            response = exc.response
            return MutationResponse(
                ok=False,
                status_code=response.status_code if response else None,
                error=response.text if response else str(exc),
            )
        except (httpx.HTTPError, ValidationError) as exc:
            return MutationResponse(ok=False, error=str(exc))

    @classmethod
    def delete_dataset(cls, dataset_id: str) -> MutationResponse:
        """Delete a dataset."""
        try:
            client = cls._get_client()
            base_url = cls._get_base_url()
            response = client.delete(f"{base_url}/api/v1/datasets/{dataset_id}")
            response.raise_for_status()
            return MutationResponse(ok=True)
        except (httpx.HTTPError, ValidationError) as exc:
            return MutationResponse(ok=False, error=str(exc))

    @classmethod
    def execute_dataset(cls, dataset_id: str) -> MutationResponse:
        """Execute a dataset (run requests and collect rows)."""
        try:
            client = cls._get_client()
            base_url = cls._get_base_url()
            # Backend maxExecutionDuration is 10 min; use 650s to allow full run + margin.
            response = client.post(
                f"{base_url}/api/v1/datasets/{dataset_id}/execute",
                timeout=650.0,
            )
            response.raise_for_status()
            payload = transport.Dataset.model_validate(response.json())
            return MutationResponse(ok=True, data=ui_data(payload))
        except httpx.HTTPStatusError as exc:
            response = exc.response
            return MutationResponse(
                ok=False,
                status_code=response.status_code if response else None,
                error=response.text if response else str(exc),
            )
        except (httpx.HTTPError, ValidationError) as exc:
            return MutationResponse(ok=False, error=str(exc))

    @classmethod
    def preview_dataset(cls, dataset_id: str) -> PreviewResponse:
        """Preview dataset execution (run once, don't save). Returns rows + optional error."""
        try:
            client = cls._get_client()
            base_url = cls._get_base_url()
            # Backend preview timeout is 2 min; use 150s to allow full run + margin.
            response = client.post(
                f"{base_url}/api/v1/datasets/{dataset_id}/preview",
                timeout=150.0,
            )
            response.raise_for_status()
            payload = transport.DatasetPreviewResponse.model_validate(response.json())
            return PreviewResponse.model_validate(ui_data(payload))
        except (httpx.HTTPError, ValidationError):
            return PreviewResponse(rows=[])

    @classmethod
    def regenerate_dataset(cls, dataset_id: str) -> MutationResponse:
        """Regenerate dataset rows with same config."""
        try:
            client = cls._get_client()
            base_url = cls._get_base_url()
            response = client.post(
                f"{base_url}/api/v1/datasets/{dataset_id}/regenerate",
                timeout=650.0,
            )
            response.raise_for_status()
            payload = transport.Dataset.model_validate(response.json())
            return MutationResponse(ok=True, data=ui_data(payload))
        except httpx.HTTPStatusError as exc:
            response = exc.response
            return MutationResponse(
                ok=False,
                status_code=response.status_code if response else None,
                error=response.text if response else str(exc),
            )
        except (httpx.HTTPError, ValidationError) as exc:
            return MutationResponse(ok=False, error=str(exc))

    @classmethod
    def clone_dataset(cls, dataset_id: str) -> MutationResponse:
        """Clone a dataset to create a copy."""
        try:
            client = cls._get_client()
            base_url = cls._get_base_url()
            response = client.post(
                f"{base_url}/api/v1/datasets/{dataset_id}/clone",
            )
            response.raise_for_status()
            payload = transport.Dataset.model_validate(response.json())
            return MutationResponse(ok=True, data=ui_data(payload))
        except httpx.HTTPStatusError as exc:
            response = exc.response
            return MutationResponse(
                ok=False,
                status_code=response.status_code if response else None,
                error=response.text if response else str(exc),
            )
        except (httpx.HTTPError, ValidationError) as exc:
            return MutationResponse(ok=False, error=str(exc))

    @classmethod
    def get_rows(cls, dataset_id: str, page: int = 1, page_size: int = 100) -> RowsResponse:
        """Get paginated rows from a dataset."""
        try:
            client = cls._get_client()
            base_url = cls._get_base_url()
            response = client.get(
                f"{base_url}/api/v1/datasets/{dataset_id}/rows",
                params={"page": page, "page_size": page_size},
            )
            response.raise_for_status()
            payload = transport.DatasetRowsResponse.model_validate(response.json())
            return RowsResponse.model_validate(ui_data(payload))
        except (httpx.HTTPError, ValidationError):
            return RowsResponse(rows=[], total=0, page=page, page_size=page_size)
