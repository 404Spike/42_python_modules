if __name__ == "__main__":
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    data = (
        "[ENTRY 001] New quantum algorithm discovered\n"
        "[ENTRY 002] Efficiency increased by 347%\n"
        "[ENTRY 003] Archived by Data Archivist trainee\n"
    )
    file = None
    try:
        file = open("new_discovery.txt", "w")
        file.write(data)
        print("Initializing new storage unit: new_discovery.txt")
        print("Storage unit created successfully...\n")
        print("Inscribing preservation data...")
        print(data)
        print("Data inscription complete. Storage unit sealed.")
        print("Archive 'new_discovery.txt' ready for long-term preservation.")
    except PermissionError:
        print("Permission denied: can't preserve the new discoveries")
    finally:
        if file is not None:
            file.close()
