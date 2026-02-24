import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))

    # Security check
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_dir):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if not target_dir.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_dir] 
    if args:
        command.extend(args)

    try:
        complete_process = subprocess.run(command, capture_output=True, timeout=30, text=True)
        status = "SUCCESS" if complete_process.returncode == 0 else "FAILED"

        output = (
            f"[{status}] Process exited with code {complete_process.returncode}\n"
            f"STDOUT: {complete_process.stdout.strip() if complete_process.stdout else 'None'}\n"
            f"STDERR: {complete_process.stderr.strip() if complete_process.stderr else 'None'}"
        )
        return output

    except Exception as e:
        return f"Error executing Python file: {e}"
