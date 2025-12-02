from address import extract_city, extract_state, extract_zipcode
import pytest

def test_extraxt_city():
    assert extract_city("525 S Center St, Rexburg, Idaho, ID 83460") == "Rexburg"

def test_extract_state():
    assert extract_state("525 S Center St, Rexburg, Idaho, ID 83460") == "Idaho"

def test_extract_zipcode():
    assert extract_zipcode("525 S Center St, Rexburg, Idaho, ID 83460") == "83460"

pytest.main(["-v", "--tb=line", "-rN", __file__])