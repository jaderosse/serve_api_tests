import os
import pytest


def pytest_addoption(parser):
    parser.addoption(
        "--api-key",
        action="store",
        help="TMDB API Key"
    )

    parser.addoption(
        "--auth-token",
        action="store",
        help="TMDB Bearer Authentication Token"
    )


@pytest.fixture(scope="session")
def api_key(request):
    key = request.config.getoption("--api-key")

    if not key:
        pytest.fail(
            "Missing TMDB API key. "
            "Use --api-key=<YOUR_API_KEY>"
        )

    return key


@pytest.fixture(scope="session")
def auth_token(request):
    token = request.config.getoption("--auth-token")

    if not token:
        pytest.fail(
            "Missing TMDB auth token. "
            "Use --auth-token=<YOUR_AUTH_TOKEN>"
        )

    return token


@pytest.fixture(scope="session")
def base_url():
    return "https://api.themoviedb.org/3"


def pytest_configure():
    pytest.movie_id = 0
    pytest.account_id = 0

