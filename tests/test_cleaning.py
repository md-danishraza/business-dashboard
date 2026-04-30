import pytest
import pandas as pd
from clean_data import is_valid_email, parse_order_date

def test_is_valid_email():
    assert is_valid_email("test@example.com") == True
    assert is_valid_email("invalid-email.com") == False
    assert is_valid_email(None) == False

def test_parse_order_date():
    # Test YYYY-MM-DD
    assert parse_order_date("2023-01-15").month == 1
    # Test DD/MM/YYYY
    assert parse_order_date("15/01/2023").day == 15
    # Test MM-DD-YYYY
    assert parse_order_date("01-15-2023").year == 2023
    # Test invalid
    assert pd.isna(parse_order_date("invalid_date"))