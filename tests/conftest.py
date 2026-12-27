from pathlib import Path

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def pytest_addoption(parser):
    parser.addoption("--offline", action="store_true",
                     help="Allow missing, untracked M25 inputs in a clean checkout.")


@pytest.fixture
def require_local(request):
    """Keep full validation strict. Never ignore a bad hash on a present file."""
    def check(*paths):
        missing = [str(path.relative_to(PROJECT_ROOT)) for path in paths if not path.is_file()]
        if missing and request.config.getoption("--offline"):
            pytest.skip("Missing local inputs: " + ", ".join(missing))
    return check
