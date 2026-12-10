from OOP_Workflow.Classes.eda.non_graphical import numeric_statistics, dataset_overview, missing_value_counts

import pandas as pd
import pytest

# normal case tests for all three functions
def test_numeric_statistics_normal():
    # Arrange
    data = pd.DataFrame({"score": [2, 4, 6]})

    # Act
    result = numeric_statistics(data)

    # Assert
    assert result["score"] == {
        "count": 3.0,
        "mean": 4.0,
        "std": 2.0,
        "min": 2.0,
        "25%": 3.0,
        "50%": 4.0,
        "75%": 5.0,
        "max": 6.0,
    }

def test_dataset_overview_normal():
    # Arrange: the first and third rows are identical
    data = pd.DataFrame({
        "name": ["Alex", "Sam", "Alex"],
        "score": [10, 20, 10],
    })

    # Act
    result = dataset_overview(data)

    # Assert
    assert result == {
        "total_rows": 3,
        "total_columns": 2,
        "duplicate_rows": 1,
    }

def test_missing_value_counts_normal():
    # Arrange
    data = pd.DataFrame({
        "name": ["Alex", None, "Sam"],
        "score": [None, 20, None],
    })

    # Act
    result = missing_value_counts(data)

    # Assert
    assert result == {
        "name": 1,
        "score": 2,
    }

# edge case tests for all three functions
def test_numeric_statistics_one_row():
    data = pd.DataFrame({"score": [5]})

    result = numeric_statistics(data)

    assert result["score"]["count"] == 1.0
    assert result["score"]["mean"] == 5.0
    assert result["score"]["std"] is None

def test_numeric_statistics_no_numeric_columns():
    data = pd.DataFrame({"name": ["Alex", "Sam"]})

    assert numeric_statistics(data) == {}

def test_dataset_overview_one_row():
    data = pd.DataFrame({"score": [5]})

    assert dataset_overview(data) == {
        "total_rows": 1,
        "total_columns": 1,
        "duplicate_rows": 0,
    }

def test_missing_value_counts_all_and_none_missing():
    data = pd.DataFrame({
        "all_missing": [None, None],
        "none_missing": [10, 20],
    })

    assert missing_value_counts(data) == {
        "all_missing": 2,
        "none_missing": 0,
    }

# Invalid input tests for all three functions
@pytest.mark.parametrize("function", [
    numeric_statistics,
    dataset_overview,
    missing_value_counts,
])
@pytest.mark.parametrize("data, expected_error", [
    (None, TypeError),
    ([1, 2, 3], TypeError),
    (pd.DataFrame(columns=["score"]), ValueError),
    (pd.DataFrame(index=[0]), ValueError),
    (pd.DataFrame([[1, 2]], columns=["score", "score"]), ValueError),
])
def test_invalid_inputs(function, data, expected_error):
    with pytest.raises(expected_error):
        function(data)