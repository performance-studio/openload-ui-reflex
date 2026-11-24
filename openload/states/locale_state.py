import reflex as rx


class LocaleState(rx.State):
    locale: str = rx.LocalStorage("en", name="openload-locale")

    @rx.var
    def is_russian(self) -> bool:
        return self.locale == "ru"

    def toggle_locale(self) -> None:
        self.locale = "en" if self.is_russian else "ru"
