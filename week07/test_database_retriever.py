from database_retriever import connect_server, select_clause, where_clause
from unittest import mock
from unittest.mock import patch
import pytest, mysql.connector

@patch("database_retriever.mysql.connector.connect")
def test_connect_server_success(mock_connect):
    """
    Tests successful connection by mocking the external database call.
    """

    fake_connection = mock.Mock() 
    mock_connect.return_value = fake_connection
    db_config = {
        "test_user": "test",
        "test_password": "test",
        "test_host": "test",
        "test_db": "test"
        }
    
    result = connect_server(**db_config)
    
    assert result is fake_connection 
    
    mock_connect.assert_called_once_with(
        **db_config
    )

def test_select_clause_valid_input():
    result = select_clause("id, user_name, Total_Amount")
    assert result == "`id`, `user_name`, `Total_Amount`"

def test_select_clause_invalid_input():
    with pytest.raises(ValueError, match="Invalid characters in column name"):
        select_clause("id; DROP TABLE users")
    with pytest.raises(ValueError, match="Invalid characters in column name"):
        select_clause("item-price")

pytest.main(["-v", "--tb=line", "-rN", __file__])
