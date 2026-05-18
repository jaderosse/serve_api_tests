import pytest
import requests
import time



@pytest.fixture(scope="session")
def test_readiness_health(base_url, api_key):
    #Basic health check, verifies API is reachable and authenticated.
    endpoint = f"{base_url}/configuration"

    response = requests.get(
        endpoint,
        params={"api_key": api_key},
    )

    assert response.status_code == 200

    data = response.json()

    assert "images" in data
    assert "change_keys" in data


def test_response_time(base_url, api_key):
    #Tests API response time, asserts response time is under 2 seconds
    endpoint = f"{base_url}/configuration"

    start_time = time.time()

    response = requests.get(
        endpoint,
        params={"api_key": api_key},
        timeout=10
    )

    elapsed = time.time() - start_time

    assert response.status_code == 200

    assert elapsed < 2.0


def test_search_movie(base_url, api_key):
    #Searches for 'Interstellar', asserts first movie returned is correct
    #Will also set global var movie_id for use in later tests
    endpoint = f"{base_url}/search/movie"

    params = {
        "api_key": api_key,
        "query": "Interstellar",
    }

    response = requests.get(endpoint, params=params)

    assert response.status_code == 200

    data = response.json()

    pytest.movie_id = data["results"][0]["id"]

    assert data["results"][0]["title"] == "Interstellar"


def test_get_account_id(base_url, api_key, auth_token):
    #Retrieves and sets global var account_id
    endpoint = f"{base_url}/account"

    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {auth_token}"
    }

    response = requests.get(endpoint, headers=headers)

    assert response.status_code == 200

    data = response.json()

    assert data["id"] is not None

    pytest.account_id = data["id"]


def test_movie_add_to_favorites(base_url, api_key, auth_token):
    #Adds previously searched movie to account favorites
    account_id = pytest.account_id
    movie_id = pytest.movie_id

    endpoint = (
        f"{base_url}/account/"
        f"{account_id}/favorite"
    )

    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "Authorization": f"Bearer {auth_token}"
    }

    payload = {
        "media_type": "movie",
        "media_id": movie_id,
        "favorite": True
    }

    response = requests.post(
        endpoint,
        params={"api_key": api_key},
        headers=headers,
        json=payload,
        timeout=10
    )

    assert response.status_code == 201

    data = response.json()

    assert data["success"] is True

def test_get_favorites(base_url, api_key, auth_token):
    #Asserts account favorites have been updated
    fav_movies = []
    account_id = pytest.account_id

    endpoint = (
        f"{base_url}/account/"
        f"{account_id}/favorite/movies"
    )

    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {auth_token}"
    }

    response = requests.get(endpoint, headers=headers)

    data = response.json()

    for i in data["results"]:
        fav_movies.append(i["title"])

    assert "Interstellar" in fav_movies










