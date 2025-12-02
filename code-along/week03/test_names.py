from names import make_full_name, extract_family_name, extract_given_name
import pytest

def test_make_full_name():
    assert  make_full_name("Fernando", "Añaña") == "Añaña; Fernando"

def test_extract_family_name():
    assert extract_family_name("Añaña; Fernando") == "Añaña"

def test_extract_given_name():
    assert extract_given_name("Añaña; Fernando") == "Fernando"

pytest.main(["-v", "--tb=line", "-rN", __file__])