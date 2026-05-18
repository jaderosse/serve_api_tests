import pytest
import requests


BASE_URL = "https://api.themoviedb.org/3"


def test_search_movie(api_key):
    #Searches for 'Interstellar' and asserts first movie returned is correct
    endpoint = f"{BASE_URL}/search/movie"

    params = {
        "api_key": api_key,
        "query": "Interstellar",
    }

    response = requests.get(endpoint, params=params)

    assert response.status_code == 200

    data = response.json()

    assert data["results"][0]["title"] == "Interstellar"

    