import os
from dotenv import load_dotenv
from pathlib import Path

if __package__:
    from .config_loader import load_config, load_bfla_config
    from .http_client import (
        check_api_connection,
        check_user_authentication,
        check_order_access,
        check_function_access,
    )
    from .detectors.bola import run_bola_test
    from .detectors.bfla import run_bfla_test
    from .cli import parse_args
    from .html_reporter import save_html_report
    from .reporter import (
        build_report,
        save_report,
        build_combined_report,
    )
else:
    from config_loader import load_config, load_bfla_config
    from http_client import (
        check_api_connection,
        check_user_authentication,
        check_order_access,
        check_function_access,
    )
    from detectors.bola import run_bola_test
    from detectors.bfla import run_bfla_test
    from cli import parse_args
    from html_reporter import save_html_report
    from reporter import (
        build_report,
        save_report,
        build_combined_report,
    )




load_dotenv(Path(__file__).resolve().parent / ".env")




def main(argv=None):
    args = parse_args(argv)

    print("=== REST API Access Control Scanner ===")

    bfla_config = None

    if args.mode == "bfla":
        config = load_bfla_config()
        bfla_config = config
    else:
        config = load_config()

        if args.mode == "all":
            bfla_config = load_bfla_config()

    base_url = config["base_url"]

    print(f"Target API: {base_url}")
    print(f"Scan mode: {args.mode.upper()}")

    total_tests = len(config["test_cases"])

    if args.mode == "all":
        total_tests += len(bfla_config["test_cases"])

    print(f"Loaded test cases: {total_tests}")

    status = check_api_connection(base_url)

    if status == 401:
        print("API is reachable.")
        print("Authentication is required (HTTP 401).")

    elif status is None:
        print("Could not connect to the API.")
        return

    else:
        print(f"API returned HTTP {status}.")
        return

    print("\n=== Authentication Tests ===")

    for username, user_config in config["users"].items():
        token = os.getenv(user_config["token_env"])

        if not token:
            print(f"{username}: token is missing")
            continue

        status, data = check_user_authentication(base_url, token)

        if status == 200:
            expected_id = user_config["user_id"]
            actual_id = data.get("id")

            if actual_id == expected_id:
                print(f"{username}: authenticated successfully")
            else:
                print(
                    f"{username}: user ID mismatch "
                    f"(expected {expected_id}, got {actual_id})"
                )
        else:
            print(f"{username}: HTTP {status}")

    report_dir = args.output_dir

    bola_report = None
    bfla_report = None

    if args.mode in ("all", "bola"):
        bola_report = run_bola_scan(config, report_dir)

    if args.mode in ("all", "bfla"):
        bfla_report = run_bfla_scan(bfla_config, report_dir)

    if bola_report is not None and bfla_report is not None:
        combined_report = build_combined_report(
            bola_report,
            bfla_report,
        )

        combined_report_path = save_report(
            combined_report,
            report_dir,
            "combined-results.json",
        )

        print(
            f"\nCombined report saved to: "
            f"{combined_report_path}"
        )

        html_report_path = save_html_report(
            combined_report,
            report_dir,
        )

        print(
            f"HTML report saved to: "
            f"{html_report_path}"
        )




def run_bola_scan(config, report_dir):
    base_url = config["base_url"]

    print("\n=== Automated BOLA Test Cases ===")

    results = {
        "PASS": 0,
        "FAIL": 0,
        "VULNERABLE": 0,
    }


    test_results = []

    for test_case in config["test_cases"]:
        test_result = run_bola_test(base_url, config, test_case)

        if test_result is None:
            results["FAIL"] += 1
            continue

        test_results.append(test_result)

        result = test_result["result"]

        if result in results:
            results[result] += 1
        else:
            results["FAIL"] += 1


    print("\n=== Test Summary ===")
    print(f"Total tests: {len(config['test_cases'])}")
    print(f"Passed: {results['PASS']}")
    print(f"Failed: {results['FAIL']}")
    print(f"BOLA findings: {results['VULNERABLE']}")




    report = build_report(
        target=base_url,
        total_tests=len(config["test_cases"]),
        results=results,
        test_results=test_results,
        finding_type="bola",
    )

    report_path = save_report(
        report,
        report_dir,
        "bola-results.json",
    )

    print(f"\nReport saved to: {report_path}")
    return report


def run_bfla_scan(bfla_config, report_dir):
    print("\n=== Automated BFLA Test Cases ===")

    bfla_results = {
        "PASS": 0,
        "FAIL": 0,
        "VULNERABLE": 0,
    }

    bfla_test_results = []

    for test_case in bfla_config["test_cases"]:
        test_result = run_bfla_test(
            bfla_config["base_url"],
            bfla_config,
            test_case,
        )

        bfla_test_results.append(test_result)
        bfla_results[test_result["result"]] += 1

    print("\n=== BFLA Test Summary ===")
    print(f"Total tests: {len(bfla_test_results)}")
    print(f"Passed: {bfla_results['PASS']}")
    print(f"Failed: {bfla_results['FAIL']}")
    print(f"BFLA findings: {bfla_results['VULNERABLE']}")

    bfla_report = build_report(
        target=bfla_config["base_url"],
        total_tests=len(bfla_test_results),
        results=bfla_results,
        test_results=bfla_test_results,
        finding_type="bfla",
    )

    bfla_report_path = save_report(
        bfla_report,
        report_dir,
        "bfla-results.json",
    )

    print(f"\nBFLA report saved to: {bfla_report_path}")
    return bfla_report



if __name__ == "__main__":
    main()
