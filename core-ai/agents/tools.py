import os
import subprocess
from typing import List

class AgentTools:
    @staticmethod
    def create_file(path: str, content: str):
        """Creates a file with the given content."""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"File created at {path}"

    @staticmethod
    def list_files(directory: str):
        """Lists files in the specified directory."""
        if not os.path.exists(directory):
            return "Directory does not exist."
        return os.listdir(directory)

    @staticmethod
    def read_file(path: str):
        """Reads the content of a file."""
        if not os.path.exists(path):
            return "File does not exist."
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    @staticmethod
    def execute_command(command: str):
        """Executes a shell command and returns the output."""
        try:
            result = subprocess.run(
                command, shell=True, capture_output=True, text=True, timeout=60
            )
            return {
                "stdout": result.stdout,
                "stderr": result.stderr,
                "exit_code": result.returncode
            }
        except Exception as e:
            return {"error": str(e)}
