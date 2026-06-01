from urllib.parse import urlparse

import trafilatura
from trafilatura.metadata import extract_metadata


class InvalidURLError(ValueError):
    """La URL no cumple el formato esperado."""


class DownloadError(RuntimeError):
    """No se pudo descargar el recurso remoto."""


class ExtractionError(RuntimeError):
    """No se pudo extraer contenido útil de la página."""


def _validate_url(url: str) -> str:
    normalized = url.strip()
    if not normalized:
        raise InvalidURLError("La URL no puede estar vacía.")

    parsed = urlparse(normalized)
    if parsed.scheme not in ("http", "https"):
        raise InvalidURLError("La URL debe usar el esquema http o https.")
    if not parsed.netloc:
        raise InvalidURLError("La URL debe incluir un host válido.")

    return normalized


def extract_main_content(url: str) -> dict[str, str | int | None]:
    """
    Descarga la URL y extrae el contenido principal con trafilatura.

    Raises:
        InvalidURLError: URL mal formada o no permitida.
        DownloadError: Fallo al obtener el HTML.
        ExtractionError: HTML obtenido pero sin contenido extraíble.
    """
    valid_url = _validate_url(url)

    try:
        downloaded = trafilatura.fetch_url(valid_url)
    except Exception as exc:
        raise DownloadError(f"No se pudo descargar la URL: {exc}") from exc

    if not downloaded:
        raise DownloadError("La descarga no devolvió contenido (respuesta vacía o bloqueada).")

    try:
        content = trafilatura.extract(
            downloaded,
            url=valid_url,
            include_comments=False,
            include_tables=True,
            output_format="txt",
        )
        metadata = extract_metadata(downloaded)
    except Exception as exc:
        raise ExtractionError(f"Error al procesar el HTML: {exc}") from exc

    if not content or not content.strip():
        raise ExtractionError(
            "No se encontró contenido principal en la página (posible paywall, SPA o página vacía)."
        )

    title = metadata.title if metadata else None

    return {
        "url": valid_url,
        "title": title,
        "content": content.strip(),
        "text_length": len(content.strip()),
    }
