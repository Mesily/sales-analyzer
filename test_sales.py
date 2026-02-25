from sales import calculate_daily_profit, calculate_summary
import pytest

def test_calculate_daily_profit():
    record = ['17-06-24',829,750,700]
    assert calculate_daily_profit(record) == 41450

def test_calculate_summary():
    data = [
        ['17-06-24',829,750,700],
        ['25-06-24',1209,750,700]
    ]
    summary = calculate_summary(data)
    assert summary['total_profit'] == 101900
    assert summary['total_liters'] == 2038


pytest.main(["-v", "--tb=line", "-rN", __file__])