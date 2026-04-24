import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    len = len(sys.argv)
    if len == 1:
        print("No arguments provided!")
    print(f"Program name: {sys.argv[0]}")
    if len > 1:
        print("Arguments received:", len - 1)
        i = 1
        while i < len:
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1
    print(f"Total arguments: {len}")
