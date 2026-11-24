import json
import re

import reflex as rx

from reflex_base.vars.base import Var
from reflex_base.vars.sequence import LiteralStringVar
from reflex_components_core.base.bare import Bare

from ..states import LocaleState
from .i18n_ru import RUSSIAN

VISIBLE_PROPERTIES = {"aria_label", "content", "label", "placeholder", "title"}
STRING_LITERAL = re.compile(r'"(?:[^"\\]|\\.)*"')


def _localized(value: LiteralStringVar) -> rx.Var | None:
    text = value._var_value
    if not isinstance(text, str) or text not in RUSSIAN:
        return None
    return rx.cond(LocaleState.is_russian, RUSSIAN[text], text)


def _localized_expression(value: rx.Var) -> rx.Var | None:
    expression = value._js_expr
    if "locale_state" in expression:
        return None
    translated = False

    def replace_literal(match: re.Match[str]) -> str:
        nonlocal translated
        text = json.loads(match.group())
        if text not in RUSSIAN:
            return match.group()
        translated = True
        return json.dumps(RUSSIAN[text])

    russian_expression = STRING_LITERAL.sub(replace_literal, expression)
    if not translated:
        return None
    russian = Var(_js_expr=russian_expression, _var_type=value._var_type, _var_data=value._var_data)
    return rx.cond(LocaleState.is_russian, russian, value)


def localize(component: rx.Component) -> rx.Component:
    if isinstance(component, Bare):
        if isinstance(component.contents, LiteralStringVar):
            translated = _localized(component.contents)
        else:
            translated = _localized_expression(component.contents)
        if translated is not None:
            component.contents = translated
    for name, value in list(component.__dict__.items()):
        if name in {"children", "contents", "_cached_render_result"}:
            continue
        if isinstance(value, LiteralStringVar) and name in VISIBLE_PROPERTIES:
            translated = _localized(value)
            if translated is not None:
                setattr(component, name, translated)
    for child in component.children:
        localize(child)
    return component
