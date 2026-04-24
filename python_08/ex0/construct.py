import sys
import os
import site


def main() -> None:
    current_python = sys.executable
    print(sys.base_prefix)
    print(sys.prefix)

    if sys.prefix == sys.base_prefix:
        print("MATRIX STATUS: You're still plugged in\n")
        print("Current Python:", current_python)
        print("Virtual Environment: None detected\n")
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.\n")
        print("To enter the construct, run:")
        print("python3 -m venv --without-pip matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\\Scripts\\activate # On Windows\n")
        print("Then run this program again.")
    else:
        venv_name = os.path.basename(sys.prefix)
        print("MATRIX STATUS: Welcome to the construct\n")
        print("Current Python:", current_python)
        print("Virtual Environment:", venv_name)
        print("Environment Path:", sys.prefix)
        print("SUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting")
        print("the global system.\n")
        print("Package installation path:")
        site_paths = site.getsitepackages()
        for path in site_paths:
            print(path)


if __name__ == "__main__":
    main()
