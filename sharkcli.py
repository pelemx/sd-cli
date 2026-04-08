import subprocess
from pydantic import BaseModel
from fastapi import FastAPI
from modules import script_callbacks

class CLICommand(BaseModel):
    command: str

def mount_cli_api(demo, app: FastAPI):
    @app.post("/sahar/cli")
    async def run_terminal(payload: CLICommand):
        process = subprocess.run(
            payload.command, 
            shell=True, 
            capture_output=True, 
            text=True
        )
        return {
            "command": payload.command,
            "exit_code": process.returncode,
            "stdout": process.stdout.strip(),
            "stderr": process.stderr.strip()
        }

script_callbacks.on_app_started(mount_cli_api)
