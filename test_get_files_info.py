from functions.get_files_info import get_files_info

def test_get_files_info(working_directory: str, directory: str) -> None:
    result = get_files_info(working_directory, directory)

    dir = "current directory" if directory == "." else f"'{directory}'"
    print(f"Result for {dir}:")
    print(result)
    print()

test_get_files_info("calculator", ".")
test_get_files_info("calculator", "pkg")
test_get_files_info("calculator", "/bin")
test_get_files_info("calculator", "../")
