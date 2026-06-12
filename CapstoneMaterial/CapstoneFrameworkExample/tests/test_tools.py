from src.agent_core import mock_tool_read_status


def test_tool_ok():
    result = mock_tool_read_status("123")
    assert result["success"] is True
    assert result["data"]["status"] == "active"


def test_tool_not_found():
    result = mock_tool_read_status("NOT_FOUND")
    assert result["success"] is False
    assert result["error"]["code"] == "NOT_FOUND"
