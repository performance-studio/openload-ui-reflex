import json

from types import SimpleNamespace

import reflex as rx

from openload import pages
from openload.shared.components.sidebar import Sidebar
from openload.shared.i18n import localize
from openload.shared.i18n_ru import RUSSIAN
from openload.states import LocaleState, SidebarState


def test_english_is_the_default_locale():
    assert LocaleState.get_fields()["locale"].default == "en"


def test_locale_toggle_switches_between_english_and_russian():
    state = SimpleNamespace(locale="en", is_russian=False)

    LocaleState.toggle_locale.fn(state)
    assert state.locale == "ru"

    state.is_russian = True
    LocaleState.toggle_locale.fn(state)
    assert state.locale == "en"


def test_literal_text_is_reactive_to_locale():
    component = localize(rx.text("Projects"))
    expression = component.children[0].contents._js_expr

    assert "locale_state" in expression
    assert '"Projects"' in expression
    assert json.dumps(RUSSIAN["Projects"]) in expression


def test_compound_text_is_reactive_to_locale():
    text = rx.cond(SidebarState.sidebar_open, "Create Project", "Creating…")
    component = localize(rx.text(text))
    expression = component.children[0].contents._js_expr

    assert "locale_state" in expression
    assert json.dumps(RUSSIAN["Create Project"]) in expression
    assert json.dumps(RUSSIAN["Creating…"]) in expression


def test_localization_preserves_option_values():
    component = localize(rx.select.content(rx.select.item("All projects", value="All projects")))
    item = component.children[0]

    assert item.value._var_value == "All projects"
    assert "locale_state" in item.children[0].contents._js_expr


def test_sidebar_contains_locale_and_theme_controls():
    component = repr(Sidebar())

    assert "toggle_locale" in component
    assert "toggleColorMode" in component
    assert "sidebar_open" in component


def test_every_page_uses_localization():
    for page_name in pages.__all__:
        component = getattr(pages, page_name)()
        assert "locale_state" in repr(component), page_name


def test_russian_translations_are_not_empty():
    assert len(RUSSIAN) > 600
    assert all(english and russian for english, russian in RUSSIAN.items())
