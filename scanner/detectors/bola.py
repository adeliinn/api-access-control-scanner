import os

if __package__ == "scanner.detectors":
    from ..http_client import check_order_access
else:
    from http_client import check_order_access




def run_bola_test(base_url, config, test_case):
    test_id = test_case["id"]
    actor = test_case["actor"]
    resource_owner = test_case["resource_owner"]
    endpoint_name = test_case["endpoint"]

    if actor == "unauthenticated":
        actor_config = {"role": "guest"}
        token = None

    elif actor == "invalid_token":
        actor_config = {"role": "guest"}
        token = "invalid-test-token"

    else:
        actor_config = config["users"][actor]
        token = os.getenv(actor_config["token_env"])

    if actor != "unauthenticated" and not token:
            print(f"[FAIL] {test_id}: Token for {actor} is missing.")

            return {
                "test_id": test_id,
                "actor": actor,
                "resource_owner": resource_owner,
                "order_id": None,
                "endpoint": endpoint_name,
                "expected_status": test_case["expected_status"],
                "actual_status": None,
                "result": "FAIL",
                "error": "Authentication token is missing",
            }

    order_id = config["resources"][f"{resource_owner}_order_id"]
    endpoint = config["endpoints"][endpoint_name]

    status, data = check_order_access(
        base_url,
        endpoint,
        order_id,
        token,
    )


    expected_status = test_case["expected_status"]
    expected_owner_id = config["users"][resource_owner]["user_id"]

    if status is None:
        result = "FAIL"

    elif (
        actor != resource_owner
        and actor_config["role"] != "admin"
        and status == 200
        and isinstance(data, dict)
        and data.get("user_id") == expected_owner_id
    ):
        result = "VULNERABLE"

    elif status != expected_status:
        result = "FAIL"

    elif status == 200 and (
        not isinstance(data, dict)
        or data.get("user_id") != expected_owner_id
    ):
        result = "FAIL"

    else:
        result = "PASS"

    print(
        f"[{result}] {test_id}: "
        f"{actor} -> {resource_owner}'s order "
        f"(ID {order_id}), endpoint={endpoint_name}, "
        f"HTTP {status}, expected {expected_status}"
    )

    return {
        "test_id": test_id,
        "actor": actor,
        "resource_owner": resource_owner,
        "order_id": order_id,
        "endpoint": endpoint_name,
        "expected_status": expected_status,
        "actual_status": status,
        "result": result,
    }
