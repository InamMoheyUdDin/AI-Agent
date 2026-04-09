from functions.get_file_content import get_file_content


def main():
    print("Test lorem.txt (should truncate):")
    result = get_file_content("calculator", "lorem.txt")
    print(f"Length: {len(result)}")
    print(result[-100:])  # show last part only
    print()

    print("Test main.py:")
    print(get_file_content("calculator", "main.py"))
    print()

    print("Test pkg/calculator.py:")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print()

    print("Test /bin/cat (should fail):")
    print(get_file_content("calculator", "/bin/cat"))
    print()

    print("Test missing file:")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))
    print()


if __name__ == "__main__":
    main()