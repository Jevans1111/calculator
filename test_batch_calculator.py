from batch_calculator import process_calculation

def test_addition():
    result = process_calculation("add", "4", "6")
    assert resullt == ("ok", 10, "")

