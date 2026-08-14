import pytest
import os

from unittest.mock import patch
import sys

# Use a fixture to monkeypatch the module imports if needed,
# but actually we can just mock out the specific module causing problems: app.tools.multimedia
import sys
from unittest.mock import MagicMock

# Mock out app.tools.multimedia to prevent it from loading vertexai models at import
sys.modules['app.tools.multimedia'] = MagicMock()

from app.tools.markdown import convert_to_markdown

def test_convert_to_markdown_basic_html():
    """Test converting basic HTML to Markdown without images."""
    html_text = "<h1>Title</h1><p>Some paragraph.</p>"
    image_urls = []

    result = convert_to_markdown(html_text, image_urls)

    assert "Title" in result
    assert "Some paragraph." in result
    assert "<h1>" not in result
    assert "<p>" not in result
    assert "![Image]" not in result

def test_convert_to_markdown_with_multiple_images():
    """Test converting HTML to Markdown and appending multiple images."""
    html_text = "<h1>Title</h1><p>Some paragraph.</p>"
    image_urls = ["http://example.com/image1.jpg", "http://example.com/image2.png"]

    result = convert_to_markdown(html_text, image_urls)

    assert "Title" in result
    assert "Some paragraph." in result
    assert "![Image](http://example.com/image1.jpg)" in result
    assert "![Image](http://example.com/image2.png)" in result

def test_convert_to_markdown_empty_html_with_images():
    """Test handling of an empty HTML string but with image URLs to append."""
    html_text = ""
    image_urls = ["http://example.com/image1.jpg"]

    result = convert_to_markdown(html_text, image_urls)

    assert "![Image](http://example.com/image1.jpg)" in result

def test_convert_to_markdown_empty_html_no_images():
    """Test handling of empty HTML and no images."""
    html_text = ""
    image_urls = []

    result = convert_to_markdown(html_text, image_urls)

    assert result.strip() == ""
