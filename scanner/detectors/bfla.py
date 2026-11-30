import os

if __package__ == "scanner.detectors":
    from ..http_client import check_function_access
else:
    from http_client import check_function_access




def run_bfla_test(base_url, config, test_case):
    test_id = test_case["id"]
    actor = test_case["actor"]
    endpoint_name = test_case["endpoint"]
    expected_status = test_case["expected_status"]

    endpoint = config["endpoints"][endpoint_name]

    if actor == "unauthenticated":
        token = None
        actor_role = None

    elif actor == "invalid_token":
        token = "invalid-test-token"
        actor_role = None

    else:
        actor_config = config["users"][actor]
        actor_role = actor_config["role"]
        token = os.getenv(actor_config["token_env"])

        if not token:
            print(f"[FAIL] {test_id}: Token for {actor} is missing.")

            return {
                "test_id": test_id,
                "actor": actor,
                "endpoint": endpoint_name,
                "expected_status": expected_status,
                "actual_status": None,
                "result": "FAIL",
                "error": "Authentication token is missing",
            }

    status, data = check_function_access(
        base_url,
        endpoint,
        token,
    )

    if (
        actor_role == "user"
        and status == 200
    ):
        result = "VULNERABLE"

    elif status == expected_status:
        result = "PASS"

    else:
        result = "FAIL"

    print(
        f"[{result}] {test_id}: "
        f"{actor} -> {endpoint_name}, "
        f"HTTP {status}, expected {expected_status}"
    )

    return {
        "test_id": test_id,
        "actor": actor,
        "endpoint": endpoint_name,
        "expected_status": expected_status,
        "actual_status": status,
        "result": result,
    }