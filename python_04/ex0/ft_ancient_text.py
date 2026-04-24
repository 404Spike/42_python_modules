if __name__ == "__main__":
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")

    try:
        file = None
        try:
            file = open("ancient_fragment.txt", "r")
            print("Accessing Storage Vault: ancient_fragment.txt")
            print("Connection established...\n")
            content = file.read()
            print("RECOVERED DATA:")
            print(content)
            print("\nData recovery complete. Storage unit disconnected.")
        except (FileNotFoundError, PermissionError):
            print("ERROR: Storage vault not found.")
        finally:
            if file is not None:
                file.close()
    except Exception as e:
        print("Error:", e)
