import requests
import socket
from urllib.parse import urlparse


def validate_target(target):
    parsed = urlparse(target)

    if parsed.scheme not in ("http", "https"):
        raise ValueError("Use a valid HTTP or HTTPS URL.")

    if parsed.hostname not in ("localhost", "127.0.0.1"):
        raise ValueError("Only local lab targets are permitted.")

    if parsed.username or parsed.password:
        raise ValueError("Credentials in URLs are not permitted.")

    return target.rstrip("/")


def main():
    try:
        target = validate_target(
            input("Enter local lab URL: ").strip()
        )
    except ValueError as e:
        print(f"[ERROR] {e}")
        return

    try:
        with requests.Session() as session:
            session.trust_env = False

            with session.get(
                target,
                timeout=5,
                allow_redirects=False,
                stream=True
            ) as response:

                print("\n[+] Status Code:", response.status_code)

                headers = response.headers
                score = 0

                checks = {
                    "X-Frame-Options": 2,
                    "Content-Security-Policy": 3,
                    "Strict-Transport-Security": 3
                }

                for header, points in checks.items():
                    if headers.get(header):
                        print(f"[+] {header} Present")
                        score += points
                    else:
                        print(f"[!] Missing {header}")

                if "Server" in headers:
                    print("[INFO] Server header disclosed")

                if "X-Powered-By" in headers:
                    print("[INFO] Technology header disclosed")

                print(f"\n[+] Header Presence Score: {score}/8")
                print("[INFO] This is not a complete security rating.")

    except requests.exceptions.RequestException as e:
        print(f"[ERROR] HTTP request failed: {e}")
        return

    print("\n[+] Checking local connectivity...\n")

    try:
        parsed = urlparse(target)
        port = parsed.port or (
            443 if parsed.scheme == "https" else 80
        )

        with socket.create_connection(
            ("127.0.0.1", port),
            timeout=3
        ):
            print(f"[+] Local service reachable on port {port}")

    except (OSError, ValueError) as e:
        print(f"[ERROR] Connection failed: {e}")

    print("\n[+] Assessment completed.")


if __name__ == "__main__":
    main()
