from functions.get_files_info import get_files_info

def main():
	output = get_files_info("calculator", ".")
	output2 = get_files_info("calculator", "pkg")
	output3 = get_files_info("calculator", "/bin")
	output4 = get_files_info("calculator", "../")

	print(f"{output}\n {output2} \n {output3} \n {output4}")

if __name__ == "__main__":
	main()
