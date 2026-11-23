"""Regression coverage for the Reflex 0.11 application boundary."""

import pytest
import reflex as rx

from openload import pages
from openload.states import (
    AppInfoState,
    RunAnalyticsState,
    ScheduledRunsState,
)
from rxconfig import config


@pytest.mark.parametrize("page_name", pages.__all__)
def test_page_factory_constructs_component(page_name):
    component = getattr(pages, page_name)()

    assert isinstance(component, rx.Component)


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


def test_production_config_preserves_same_origin_single_port_mode():
    assert config.deploy_url is None
    assert config.frontend_port == 8180
    assert config.backend_port == config.frontend_port
