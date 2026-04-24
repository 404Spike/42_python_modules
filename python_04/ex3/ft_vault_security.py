if __name__ == "__main__":
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    try:
        try:
            msg = "[CLASSIFIED] New security protocols archived"
            with open('classified_data.txt', 'r') as data_file:
                classified = data_file.read()
            with open('security_protocols.txt', 'w') as sec_file:
                sec_file.write(msg)
            print("Initiating secure vault access...")
            print("Vault connection established with failsafe protocols\n")
            print("SECURE EXTRACTION:")
            print(classified)
            print("\nSECURE PRESERVATION:")
            print(msg)
            print("Vault automatically sealed upon completion\n")
            print("All vault operations completed with maximum security.")
        except (FileNotFoundError, PermissionError) as e:
            print(e)
    except Exception as e:
        print("Error:", e)
