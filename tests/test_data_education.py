import pytest
from econofin.core.exceptions import InvalidInputError
from econofin.data import describe_numeric_columns, missing_value_report, validate_records
from econofin.education import explain_metric


def test_record_helpers():
    rows = [{"year": "2024", "gdp": "100"}, {"year": "2025", "gdp": "110"}]
    validate_records(rows, ["year", "gdp"])
    assert missing_value_report(rows) == {"gdp": 0, "year": 0}
    assert describe_numeric_columns(rows, ["gdp"])["gdp"]["mean"] == pytest.approx(105)


def test_validation_and_explanations():
    with pytest.raises(InvalidInputError):
        validate_records([{"a": 1}], ["b"])
    assert "formula" in explain_metric("npv")
