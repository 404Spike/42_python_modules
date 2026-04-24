if __name__ == "__main__":
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===")
    try:
        try:
            print("\nCRISIS ALERT: Attempting access to 'lost_archive.txt'...")
            with open("lost_archive.txt", "r") as lost_arch:
                lost_mes = lost_arch.read()
        except (FileNotFoundError, PermissionError):
            print("RESPONSE: Archive not found in storage matrix")
            print("STATUS: Crisis handled, system stable")

        try:
            print("\nCRISIS ALERT: Attempting access to 'classified_vault.txt'...")
            with open("classified_vault.txt", "r") as clas_vault:
                clas_mes = clas_vault.read()
        except (FileNotFoundError, PermissionError):
            print("RESPONSE: Security protocols deny access")
            print("STATUS: Crisis handled, security maintained")

        try:
            print(
                "\nROUTINE ACCESS: Attempting access to 'standard_archive.txt'..."
            )
            with open("standard_archive.txt", "r") as std_arch:
                std_mes = std_arch.read()
            print(f"SUCCESS: Archive recovered - {std_mes}")
            print("STATUS: Normal operations resumed")
        except (FileNotFoundError, PermissionError) as e:
            print(e)
    except Exception as e:
        print("Error:", e)
    print("\nAll crisis scenarios handled successfully. Archives secure.")
