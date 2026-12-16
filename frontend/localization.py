from pathlib import Path
from xml.etree import ElementTree


_RESOURCE_FILE = Path(__file__).with_name("strings.resx")
_RESOURCE_ROOT = ElementTree.parse(_RESOURCE_FILE).getroot()
_RESOURCES: dict[str, str] = {}

for _resource in _RESOURCE_ROOT.findall("data"):
    _name = _resource.get("name")
    _value = _resource.findtext("value")
    if _name is None or _value is None:
        raise ValueError("El archivo de recursos contiene una entrada incompleta.")
    _RESOURCES[_name] = _value


def get_text(key: str, language: str, **values: object) -> str:
    resource_key = f"{language}.{key}"
    if resource_key not in _RESOURCES:
        raise KeyError(f"No existe el recurso de texto '{resource_key}'.")
    return _RESOURCES[resource_key].format(**values)
