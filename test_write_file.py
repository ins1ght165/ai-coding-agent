from functions.write_file import write_file

def main():
	result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
	result2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
	result3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
	
	print(result, result2, result3)

if __name__ == "__main__":
	main()
