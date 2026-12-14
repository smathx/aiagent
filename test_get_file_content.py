from functions.get_file_content import get_file_content

def test_get_file_content(working_directory: str, file_path: str) -> None:
    result = get_file_content(working_directory, file_path)

    print(f"Result for '{file_path}':")
    print(result)
    print()


result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")
print()

test_get_file_content("calculator", "main.py")
test_get_file_content("calculator", "pkg/calculator.py")
test_get_file_content("calculator", "/bin/cat")
test_get_file_content("calculator", "pkg/does_not_exist.py")
