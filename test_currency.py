from currency import inr_to_usd

def test_inr_to_usd():
    assert inr_to_usd(980) == 10

def test_inr_to_usd_another():
    assert inr_to_usd(1960) == 20