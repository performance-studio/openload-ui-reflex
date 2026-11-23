"""Helpers for generated backend transport models."""

from functools import cache

from pydantic import BaseModel, TypeAdapter


@cache
def list_adapter(model_type: type[BaseModel]) -> TypeAdapter:
    return TypeAdapter(list[model_type])


def validate_list(model_type: type[BaseModel], payload) -> list[BaseModel]:
    return list_adapter(model_type).validate_python(payload)


def ui_data(model: BaseModel) -> dict:
    return model.model_dump(mode="json", exclude_none=True)
