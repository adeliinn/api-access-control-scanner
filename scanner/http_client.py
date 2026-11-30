import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen




def check_api_connection(base_url):
    url = base_url.rstrip("/") + "/api/user"

    request = Request(
        url,
        headers={"Accept": "application/json"},
        method="GET",
    )

    try:
        with urlopen(request, timeout=5) as response:
            return response.status

    except HTTPError as error:
        return error.code

    except URLError as error:
        print(f"Connection error: {error.reason}")
        return None


def check_user_authentication(base_url, token):
    url = base_url.rstrip("/") + "/api/user"

    request = Request(
        url,
        headers={
            "Accept": "application/json",
            "Authorization": f"Bearer {token}",
        },
        method="GET",
    )

    try:
        with urlopen(request, timeout=5) as response:
            return response.status, json.load(response)

    except HTTPError as error:
        return error.code, {}

    except URLError as error:
        print(f"Connection error: {error.reason}")
        return None, {}




def check_order_access(base_url, endpoint, order_id, token=None):
    url = (
        base_url.rstrip("/")
        + endpoint.replace("{id}", str(order_id))
    )

    headers = {
    "Accept": "application/json",
    }

    if token:
        headers["Authorization"] = f"Bearer {token}"

    request = Request(
        url,
        headers=headers,
        method="GET",
    )

    try:
        with urlopen(request, timeout=5) as response:
            return response.status, json.load(response)

    except HTTPError as error:
        return error.code, {}

    except URLError as error:
        print(f"Connection error: {error.reason}")
        return None, {}

    except json.JSONDecodeError:
        print("Invalid JSON response from API.")
        return None, {}

    except TimeoutError:
        print("Request timeout.")
        return None, {}




def check_function_access(base_url, endpoint, token=None):
    url = base_url.rstrip("/") + endpoint

    headers = {
        "Accept": "application/json",
    }

    if token:
        headers["Authorization"] = f"Bearer {token}"

    request = Request(
        url,
        headers=headers,
        method="GET",
    )

    try:
        with urlopen(request, timeout=5) as response:
            return response.status, json.load(response)

    except HTTPError as error:
        return error.code, {}

    except URLError as error:
        print(f"Connection error: {error.reason}")
        return None, {}

    except json.JSONDecodeError:
        print("Invalid JSON response from API.")
        return None, {}

    except TimeoutError:
        print("Request timeout.")
        return None, {}