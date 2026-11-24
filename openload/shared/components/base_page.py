import reflex as rx

from ...states import LocaleState, SidebarState
from ..i18n import localize
from .sidebar import Sidebar


def language_toggle() -> rx.Component:
    return rx.button(
        rx.icon("languages"),
        rx.cond(LocaleState.is_russian, "EN", "RU"),
        aria_label=rx.cond(
            LocaleState.is_russian,
            "Switch to English",
            "Switch to Russian",
        ),
        title=rx.cond(
            LocaleState.is_russian,
            "Switch to English",
            "Switch to Russian",
        ),
        on_click=LocaleState.toggle_locale,
        size="2",
        variant="soft",
    )


def base_page(page: rx.Component) -> rx.Component:
    return localize(
        rx.hstack(
            Sidebar(),
            rx.box(
                rx.vstack(
                    page,
                    rx.hstack(
                        language_toggle(),
                        rx.color_mode.button(),
                        position="top-right",
                        spacing="2",
                        padding="1em",
                    ),
                    width="100%",
                    min_height="100vh",
                    spacing="0",
                ),
                margin_left=rx.cond(SidebarState.sidebar_open, "16em", "4.5em"),
                margin_right="1em",
                transition="margin-left 0.3s ease",
                width="100%",
                min_height="100vh",
            ),
            width="100%",
            min_height="100vh",
        )
    )
