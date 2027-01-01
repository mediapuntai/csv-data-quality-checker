import pandas as pd

from src.validator import calculate_quality_metrics


def test_missing_values():
    # Arrange
    data = {
        "name": ["Anna", "Mikko", "Liisa", "Pekka"],
        "age": [25, None, 32, 41],
        "city": ["Helsinki", "Turku", None, "Tampere"]
    }

    df = pd.DataFrame(data)

    # Act
    metrics = calculate_quality_metrics(df)

    # Assert
    assert metrics["missing_values"] == 2


