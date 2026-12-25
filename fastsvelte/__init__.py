from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

PKG_DIR = Path(__file__).resolve().parent


def FastSvelte(app: FastAPI, svelte_dir: str | Path | None = None) -> FastAPI:
    """Attach the svelte/ folder and esm.sh loader route to an existing FastAPI app."""
    candidates = [
        Path(svelte_dir) if svelte_dir else None,
        Path.cwd() / "svelte",
        PKG_DIR / "svelte",
    ]
    resolved_svelte = next((p for p in candidates if p and p.is_dir()), None)

    if resolved_svelte is None:
        raise FileNotFoundError(
            "Could not find a 'svelte/' folder in the current directory or package."
        )

    if not (resolved_svelte / "App.svelte").is_file():
        raise FileNotFoundError(
            f"Could not find 'App.svelte' inside '{resolved_svelte}'."
        )

    app.mount("/svelte", StaticFiles(directory=resolved_svelte), name="svelte")

    @app.get("/")
    def index():
        return FileResponse(PKG_DIR / "base.html")

    return app


def create_app(svelte_dir: str | Path | None = None) -> FastAPI:
    app = FastAPI()
    return FastSvelte(app, svelte_dir)


app = create_app()