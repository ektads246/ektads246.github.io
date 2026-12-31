import pytest

from app import main


@pytest.fixture(autouse=True)
def reset_rate_limit():
    main.recent_requests.clear()