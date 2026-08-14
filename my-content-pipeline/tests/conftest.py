import sys
from unittest.mock import Mock

# Pre-emptively mock the expensive vertexai calls in the agents
mock_vertexai = Mock()
sys.modules['vertexai'] = mock_vertexai
sys.modules['vertexai.generative_models'] = mock_vertexai
sys.modules['vertexai.vision_models'] = mock_vertexai
