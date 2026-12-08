from importlib.metadata import distribution
from pathlib import Path

import papilio_tabular


def test_wheel_keeps_formats_and_dependency_injection_optional() -> None:
    package = distribution("papilio-tabular")
    extras = package.metadata.get_all("Provides-Extra") or ()
    assert {"all", "delimited", "dishka", "excel", "jsonl"} == set(extras)
    assert all("extra ==" in rule for rule in package.requires or ())
    module_file = papilio_tabular.__file__
    assert module_file is not None
    assert Path(module_file).with_name("py.typed").is_file()
