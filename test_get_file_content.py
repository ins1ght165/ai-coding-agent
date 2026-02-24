from functions.get_file_content import get_file_content


def main():
	result = get_file_content("calculator", "lorem.txt")
	result2 = get_file_content("calculator", "main.py")
	result3 = get_file_content("calculator", "pkg/calculator.py")
	result4 = get_file_content("calculator", "/bin/cat")
	result5 = get_file_content("calculator", "pkg/does_not_exist.py")

	print(f"{result} \n {result2}\n {result3}\n {result4}\n {result5}")

if __name__ == "__main__":
	main()
