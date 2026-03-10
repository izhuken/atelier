from typing import Literal


def compress_metric_name(
    name: Literal["Метр"] | Literal["Килограмм"] | Literal["Штука"],
) -> str:
    translation_list = {"метр": "м.", "килограмм": "кг.", "штука": "шт."}
    return translation_list.get(name.lower(), "")
