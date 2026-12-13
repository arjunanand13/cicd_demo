from app import calculate_bill, check_customer


def test_calculate_bill():
    assert calculate_bill(10, 5) == 50
    
def test_customer():
    assert check_customer(20) == "Eligible"
    
def test_minor_customer():
    assert check_customer(15) == "Not Eligible"