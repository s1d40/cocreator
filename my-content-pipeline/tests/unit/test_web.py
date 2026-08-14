import pytest
from unittest.mock import patch, Mock
import requests
from app.tools.web import extract_content_from_url

@patch('app.tools.web.requests.get')
def test_extract_content_from_url_success(mock_get):
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.content = b"<html><body><h1>Title</h1><p>Content paragraph</p></body></html>"
    mock_get.return_value = mock_response

    result = extract_content_from_url("http://example.com")

    assert result == "TitleContent paragraph"
    mock_get.assert_called_once_with("http://example.com")

@patch('app.tools.web.requests.get')
def test_extract_content_from_url_removes_scripts_and_styles(mock_get):
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.content = b"""
    <html>
        <head>
            <style>body { color: red; }</style>
            <script>alert('hello');</script>
        </head>
        <body>
            <h1>Title</h1>
            <p>Content paragraph</p>
            <script>console.log('world');</script>
        </body>
    </html>
    """
    mock_get.return_value = mock_response

    result = extract_content_from_url("http://example.com")

    assert "color: red" not in result
    assert "alert('hello')" not in result
    assert "console.log('world')" not in result
    assert "Title" in result
    assert "Content paragraph" in result

@patch('app.tools.web.requests.get')
def test_extract_content_from_url_request_exception(mock_get):
    mock_get.side_effect = requests.exceptions.RequestException("Connection error")

    result = extract_content_from_url("http://example.com")

    assert result == "Error fetching URL: Connection error"
