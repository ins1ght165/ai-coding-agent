import os

def get_files_info(working_directory, directory="."):
	files = []

	working_dir_abs = os.path.abspath("calculator")
	target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

	is_dir = os.path.isdir(target_dir)

	# Will be True or False
	valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

	if not valid_target_dir:
		return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'


	if not is_dir:
		return f'Error: "{directory}" is not a directory' 

	try:
		items = os.listdir(target_dir)
	except:
		return f"There are no files located in {target_dir}"

	for item in items:
		full = os.path.join(target_dir, item)
		files.append(f"- {item}: file_size={os.path.getsize(full)}bytes, is_dir={os.path.isdir(full)}")
	result = "\n".join(files)

	return result

