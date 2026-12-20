"""Определение размеров PNG через FastAPI."""

from io import BytesIO

from fastapi import FastAPI, UploadFile
from fastapi.staticfiles import StaticFiles
from PIL import Image

app = FastAPI()


@app.get("/login")
def login() -> dict[str, str]:
    """Вернуть логин автора в Moodle."""
    return {"author": "1155283"}


@app.post("/size2json")
def dimensions(image: UploadFile | None = None) -> dict[str, int | str]:
    """Декодировать PNG размером до 5 МиБ и 12 млн пикселей."""
    error = {"result": "invalid filetype"}
    if image is None or (image.size or 0) > 5 * 1024**2:
        return error
    data = image.file.read()
    try:
        with Image.open(BytesIO(data), formats=["PNG"]) as png:
            if png.width * png.height > 12_000_000:
                return error
            png.verify()
        with Image.open(BytesIO(data), formats=["PNG"]) as png:
            png.load()
            return {"width": png.width, "height": png.height}
    except (OSError, ValueError, SyntaxError, Image.DecompressionBombError):
        return error


app.mount("/", StaticFiles(directory="dist", html=True, check_dir=False))
