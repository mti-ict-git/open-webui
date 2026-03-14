from fastapi import FastAPI
import subprocess
import tempfile

app = FastAPI()

@app.post("/execute")
async def execute(payload: dict):

    code = payload.get("code")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as f:
        f.write(code.encode())
        path = f.name

    result = subprocess.run(
        ["python", path],
        capture_output=True,
        text=True
    )

    return {
        "stdout": result.stdout,
        "stderr": result.stderr
    }
