import sys


def check_versions(package_registry: dict, required_packages: dict) -> bool:
    all_ok = True
    for name, required_ver in required_packages.items():
        actual_ver = str(
            getattr(package_registry.get(name), "__version__", "0.0.0")
            )

        if actual_ver != required_ver:
            print(
                f"[VERSION ERROR] {name}: {actual_ver} "
                f"is different than {required_ver}"
            )
            all_ok = False
    return all_ok


def main() -> None:
    try:
        required_packages = {
            "numpy": "1.25.0",
            "pandas": "2.1.0",
            "matplotlib": "3.7.2",
        }
        unmet_dependencies = False
        package_registry = {}

        print("\n=== LOADING STATUS: Loading programs... ===\n")
        for package_name, package_version in required_packages.items():
            try:
                package_registry[package_name] = __import__(package_name)
                print(f"[OK] {package_name} ready")
            except ImportError:
                unmet_dependencies = True
                print(
                    f"[MISSING] {package_name}: "
                    f"pip install {package_name}=={package_version} "
                    f"/ python3 -m poetry add {package_name}@{package_version}"
                )

        if unmet_dependencies:
            sys.exit(1)

        print()
        for package_name, module_ref in package_registry.items():
            print(
                f"{package_name} version: "
                f"{getattr(module_ref, '__version__', '0.0.0')}"
            )

        if not check_versions(package_registry, required_packages):
            sys.exit()

        numpy_engine = package_registry["numpy"]
        pandas_engine = package_registry["pandas"]
        pyplot_interface = __import__("matplotlib.pyplot", fromlist=["pyplot"])

        random_data_set = numpy_engine.random.rand(1000)
        table = pandas_engine.DataFrame(random_data_set, columns=["values"])

        print("\nAnalyzing Matrix data...")
        print("Processing 1000 data points...")
        print("Generating visualization...\n")

        pyplot_interface.hist(table["values"], bins=30, color="green")
        pyplot_interface.title("Matrix Data Distribution")
        pyplot_interface.savefig("matrix_analysis.png")
        pyplot_interface.close()

        print("Analysis complete!")
        print("Results saved to matrix_analysis.png")
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
