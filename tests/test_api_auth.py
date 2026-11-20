"""UI clients attach the configured backend bearer token."""

from unittest.mock import patch

from openload.core.api._base import BaseAPIClient


class AuthenticatedClient(BaseAPIClient):
    _client = None


class AnonymousClient(BaseAPIClient):
    _client = None


def test_backend_api_token_becomes_bearer_header():
    with patch.dict("os.environ", {"BACKEND_API_TOKEN": "secret"}, clear=True):
        client = AuthenticatedClient._get_client()
        try:
            assert client.headers["Authorization"] == "Bearer secret"
        finally:
            client.close()
            AuthenticatedClient._client = None


def test_empty_backend_api_token_adds_no_header():
    with patch.dict("os.environ", {"BACKEND_API_TOKEN": ""}, clear=True):
        client = AnonymousClient._get_client()
        try:
            assert "Authorization" not in client.headers
        finally:
            client.close()
            AnonymousClient._client = None
