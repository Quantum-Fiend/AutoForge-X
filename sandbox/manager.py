import docker
import os
import tempfile

class SandboxManager:
    def __init__(self):
        self.client = docker.from_env()

    def run_code(self, language: str, code: str):
        """Runs code in a secure Docker container and returns the output/errors."""
        
        # Mapping languages to Docker images
        images = {
            "python": "python:3.10-slim",
            "node": "node:18-slim",
            "go": "golang:1.20-alpine",
            "rust": "rust:1.70-slim"
        }

        image = images.get(language.lower())
        if not image:
            return {"error": f"Unsupported language: {language}"}

        with tempfile.TemporaryDirectory() as tmp_dir:
            file_name = self._get_filename(language)
            file_path = os.path.join(tmp_dir, file_name)
            
            with open(file_path, "w") as f:
                f.write(code)

            try:
                container = self.client.containers.run(
                    image=image,
                    command=self._get_command(language, file_name),
                    volumes={tmp_dir: {"bind": "/app", "mode": "rw"}},
                    working_dir="/app",
                    remove=True,
                    stdout=True,
                    stderr=True,
                    mem_limit="128m",
                    cpu_period=100000,
                    cpu_quota=50000, # 50% CPU
                    timeout=30
                )
                return {"output": container.decode("utf-8"), "error": None}
            except docker.errors.ContainerError as e:
                return {"output": None, "error": e.stderr.decode("utf-8")}
            except Exception as e:
                return {"output": None, "error": str(e)}

    def _get_filename(self, language: str):
        exts = {"python": "main.py", "node": "main.js", "go": "main.go", "rust": "main.rs"}
        return exts.get(language.lower(), "script")

    def _get_command(self, language: str, filename: str):
        cmds = {
            "python": f"python {filename}",
            "node": f"node {filename}",
            "go": f"go run {filename}",
            "rust": f"rustc {filename} && ./main"
        }
        return cmds.get(language.lower())

if __name__ == "__main__":
    # Test
    sm = SandboxManager()
    res = sm.run_code("python", "print('Hello from Sandbox!')")
    print(res)
