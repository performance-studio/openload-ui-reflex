"""Regression coverage for the Reflex 0.11 application boundary."""

import asyncio

from types import SimpleNamespace

import pytest
import reflex as rx

import openload.states.run_analytics_state as analytics_state_module

from openload import pages
from openload.pages.analytics_run.common import run_analytics_loaded_view
from openload.shared.components.base_page import base_page
from openload.states import (
    AppInfoState,
    RunAnalyticsState,
    ScheduledRunsState,
)
from rxconfig import config


def _rendered_nodes(component):
    pending = [component.render()]
    nodes = []
    while pending:
        node = pending.pop()
        if isinstance(node, dict):
            nodes.append(node)
            pending.extend(node.values())
        elif isinstance(node, (list, tuple)):
            pending.extend(node)
    return nodes


@pytest.mark.parametrize("page_name", pages.__all__)
def test_page_factory_constructs_component(page_name):
    component = getattr(pages, page_name)()

    assert isinstance(component, rx.Component)


def test_planned_payload_wraps_long_values_without_horizontal_overflow():
    nodes = _rendered_nodes(run_analytics_loaded_view())

    assert all(node.get("name") != "SyntaxHighlighter" for node in nodes)
    payload_pre = next(
        node for node in nodes if node.get("name", "").strip('"') == "pre" and "planned_payload_json" in repr(node)
    )
    styles = " ".join(payload_pre["props"])
    assert '["whiteSpace"] : "pre-wrap"' in styles
    assert '["overflowWrap"] : "anywhere"' in styles
    assert '["maxWidth"] : "100%"' in styles
    assert '["minWidth"] : "0"' in styles


def test_base_page_content_uses_remaining_flex_width():
    nodes = _rendered_nodes(base_page(rx.box()))
    content = next(node for node in nodes if any("margin-left 0.3s ease" in prop for prop in node.get("props", [])))
    styles = " ".join(content["props"])
    assert '["flex"] : "1"' in styles
    assert '["width"] : "auto"' in styles
    assert '["minWidth"] : "0"' in styles


@pytest.mark.parametrize(
    ("state", "handler_name"),
    [
        (RunAnalyticsState, "poll_progress"),
        (RunAnalyticsState, "auto_refresh_error_events"),
        (AppInfoState, "run_auto_refresh"),
        (ScheduledRunsState, "toggle_current_scheduled_run"),
        (ScheduledRunsState, "exec_go_prev"),
        (ScheduledRunsState, "exec_go_next"),
    ],
)
def test_background_handlers_remain_registered(state, handler_name):
    handler = getattr(state, handler_name)

    assert handler.is_background is True
    assert handler.fn.__name__ == handler_name


def test_terminal_empty_history_clears_live_chart(monkeypatch):
    async def no_sleep(_seconds):
        return None

    progress = SimpleNamespace(
        status="failed",
        history=[],
        error_events=[],
        total_requests=0,
        total_failures=0,
    )
    monkeypatch.setattr(analytics_state_module.asyncio, "sleep", no_sleep)
    monkeypatch.setattr(
        analytics_state_module.AnalyticsAPIClient,
        "get_run_progress",
        lambda _run_id: progress,
    )
    monkeypatch.setattr(analytics_state_module, "get_run", lambda _run_id: None)
    monkeypatch.setattr(analytics_state_module, "get_history_data", lambda _run_id: [])
    monkeypatch.setattr(analytics_state_module, "get_request_stats", lambda *_args: [])
    monkeypatch.setattr(
        analytics_state_module,
        "get_error_events",
        lambda *_args: SimpleNamespace(events=[], total=0),
    )

    state = RunAnalyticsState()
    state._is_polling = True
    state._poll_generation = 1
    state.analytics_chart_data = [{"requests": 123}]

    async def run_handler():
        async for _ in RunAnalyticsState.poll_progress.fn(state, "run-empty", 1):
            pass

    asyncio.run(run_handler())

    assert state.analytics_chart_data == []


def test_production_config_preserves_same_origin_single_port_mode():
    assert config.deploy_url is None
    assert config.frontend_port == 8180
    assert config.backend_port == config.frontend_port
