import reflex as rx

from ...states import SidebarState
from ..i18n import localize
from .sidebar import Sidebar


def base_page(page: rx.Component) -> rx.Component:
    return localize(
        rx.hstack(
            Sidebar(),
            rx.box(
                rx.vstack(
                    page,
                    width="100%",
                    min_height="100vh",
                    spacing="0",
                ),
                margin_left=rx.cond(SidebarState.sidebar_open, "16em", "4.5em"),
                margin_right="1em",
                transition="margin-left 0.3s ease",
                flex="1",
                width="auto",
                min_width="0",
                min_height="100vh",
            ),
            width="100%",
            min_height="100vh",
        )
    )
