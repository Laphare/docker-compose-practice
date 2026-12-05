from data_pipeline.transform import clean_names


def test_clean_names():
    result = clean_names([" john ", "DAVID", " peter"])
    assert result == ["John", "David", "Peter"]