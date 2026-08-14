import pytest
from unittest.mock import patch, MagicMock
from google.api_core import exceptions

from app.utils.gcs import create_bucket_if_not_exists

@patch('app.utils.gcs.storage.Client')
def test_create_bucket_if_not_exists_already_exists(mock_client_class):
    # Setup mock
    mock_client = mock_client_class.return_value

    # Execute
    create_bucket_if_not_exists("my-bucket", "my-project", "us-east1")

    # Assert
    mock_client_class.assert_called_once_with(project="my-project")
    mock_client.get_bucket.assert_called_once_with("my-bucket")
    mock_client.create_bucket.assert_not_called()

@patch('app.utils.gcs.storage.Client')
def test_create_bucket_if_not_exists_needs_creation(mock_client_class):
    # Setup mock
    mock_client = mock_client_class.return_value
    mock_client.get_bucket.side_effect = exceptions.NotFound("Bucket not found")

    mock_bucket = MagicMock()
    mock_bucket.name = "my-bucket"
    mock_bucket.location = "us-east1"
    mock_client.create_bucket.return_value = mock_bucket

    # Execute
    create_bucket_if_not_exists("my-bucket", "my-project", "us-east1")

    # Assert
    mock_client_class.assert_called_once_with(project="my-project")
    mock_client.get_bucket.assert_called_once_with("my-bucket")
    mock_client.create_bucket.assert_called_once_with(
        "my-bucket",
        location="us-east1",
        project="my-project",
    )

@patch('app.utils.gcs.storage.Client')
def test_create_bucket_if_not_exists_strips_gs_prefix(mock_client_class):
    # Setup mock
    mock_client = mock_client_class.return_value

    # Execute
    create_bucket_if_not_exists("gs://my-bucket", "my-project", "us-east1")

    # Assert
    mock_client_class.assert_called_once_with(project="my-project")
    mock_client.get_bucket.assert_called_once_with("my-bucket")
    mock_client.create_bucket.assert_not_called()

@patch('app.utils.gcs.storage.Client')
def test_create_bucket_if_not_exists_strips_gs_prefix_needs_creation(mock_client_class):
    # Setup mock
    mock_client = mock_client_class.return_value
    mock_client.get_bucket.side_effect = exceptions.NotFound("Bucket not found")

    mock_bucket = MagicMock()
    mock_bucket.name = "my-bucket"
    mock_bucket.location = "us-east1"
    mock_client.create_bucket.return_value = mock_bucket

    # Execute
    create_bucket_if_not_exists("gs://my-bucket", "my-project", "us-east1")

    # Assert
    mock_client_class.assert_called_once_with(project="my-project")
    mock_client.get_bucket.assert_called_once_with("my-bucket")
    mock_client.create_bucket.assert_called_once_with(
        "my-bucket",
        location="us-east1",
        project="my-project",
    )
