"""Generated transport models must protect UI presentation models from drift."""

from openload.core.api import generated as transport
from openload.core.api._generated import ui_data
from openload.shared.models import RunEntity, RunProgressEntity


def test_generated_run_converts_to_ui_entity_with_json_values():
    payload = transport.Run.model_validate(
        {
            "run_id": "run_1",
            "name": "smoke",
            "status": "RUNNING",
            "kind": "ws",
            "created_at": "2026-01-01T00:00:00Z",
        }
    )

    entity = RunEntity.model_validate(ui_data(payload))

    assert entity.status == "running"
    assert entity.kind == "websocket"
    assert entity.created_at == "2026-01-01T00:00:00Z"


def test_generated_progress_converts_history_and_normalizes_status():
    history = dict.fromkeys(transport.HistorySnapshot.model_fields, 0)
    history.update(timestamp=1, user_count=1, req_per_sec=3)
    payload = transport.RunProgressResponse.model_validate(
        {
            "run_id": "run_1",
            "status": "RUNNING",
            "elapsed_sec": 1,
            "duration_sec": 2,
            "total_requests": 3,
            "total_failures": 0,
            "history": [history],
            "routes": [],
        }
    )

    entity = RunProgressEntity.model_validate(ui_data(payload))

    assert entity.status == "running"
    assert entity.history is not None
    assert entity.history[0].req_per_sec == 3
