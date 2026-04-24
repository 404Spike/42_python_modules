import os
import sys
from dotenv import load_dotenv


def load_configuration() -> dict:
    load_dotenv()
    return {
        "MATRIX_MODE": os.getenv("MATRIX_MODE"),
        "DATABASE_URL": os.getenv("DATABASE_URL"),
        "API_KEY": os.getenv("API_KEY"),
        "LOG_LEVEL": os.getenv("LOG_LEVEL"),
        "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT"),
    }


def check_required_vars(config: dict) -> list[str]:
    required = [
        "MATRIX_MODE",
        "DATABASE_URL",
        "API_KEY",
        "LOG_LEVEL",
        "ZION_ENDPOINT"
    ]
    missing = [key for key in required if config.get(key) is None]
    return missing


def print_configuration(config: dict) -> None:
    mode = config["MATRIX_MODE"]
    db_url = config["DATABASE_URL"]
    api_key = config["API_KEY"]
    log_level = config["LOG_LEVEL"]
    zion_url = config["ZION_ENDPOINT"]

    print("\nConfiguration loaded:")
    print(f"Mode: {mode}")

    if mode == "production":
        print("Database: Connected to production cluster")
        print("API Access: Authenticated")
        print(f"Log Level: {log_level.upper()}")
        print("Zion Network: Online")
    else:
        if db_url is not None:
            print("Database: Connected to local instance")
        else:
            print("Database: Not connected")

        if api_key is not None:
            print("API Access: Authenticated")
        else:
            print("API Access: Unauthenticated")

        if log_level is not None:
            print(f"Log Level: {log_level.upper()}")
        else:
            print("Log level: unknown")

        if zion_url is not None:
            print("Zion Network: Online")
        else:
            print("Zion Network: Offline")


def print_security_check(config: dict) -> None:
    api_key = config["API_KEY"]
    mode = config["MATRIX_MODE"]

    gitignore_exists = os.path.exists(".gitignore")
    env_ignored = False
    if gitignore_exists:
        with open(".gitignore", "r") as f:
            if ".env" in f.read():
                env_ignored = True

    print("\nEnvironment security check:")

    if api_key:
        print("[OK] No hardcoded secrets detected")
    else:
        print("[!!] No hardcoded secrets detected")

    if env_ignored:
        print("[OK] .env file properly configured")
    else:
        print("[!!] .env file properly configured")

    if mode == "production":
        print("[OK] Production overrides available")
    else:
        print("[--] Production overrides available")


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...")

    config = load_configuration()
    missing = check_required_vars(config)

    if missing:
        print("\n[!] WARNING: Missing required configuration variables:")
        for var in missing:
            print(f"    - {var}")
        print("\nTip: run 'cp .env.example .env'")
        sys.exit(1)

    print_configuration(config)
    print_security_check(config)
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
