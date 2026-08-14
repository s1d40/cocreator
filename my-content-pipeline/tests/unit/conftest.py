import pytest
from unittest.mock import patch, MagicMock
import sys

# Mock google auth to avoid GoogleAuthError during test collection
@pytest.fixture(autouse=True)
def mock_google_auth():
    with patch('google.auth.default', return_value=(MagicMock(), 'mocked-project-id')):
        yield

# Mock vertexai and google cloud modules
sys.modules['vertexai'] = MagicMock()
sys.modules['vertexai.vision_models'] = MagicMock()
sys.modules['vertexai.generative_models'] = MagicMock()
sys.modules['google.cloud'] = MagicMock()
sys.modules['google.cloud.texttospeech'] = MagicMock()
