# Web Scraper API (FastAPI + Trafilatura)

Microservicio de extracción de contenido web, optimizado para despliegue en [Railway](https://railway.app/) mediante Nixpacks.

## Requisitos

- Python 3.11+ (recomendado)
- `pip`

## Ejecución en local

```bash
# Crear y activar entorno virtual
python -m venv .venv

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# Linux / macOS
# source .venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Levantar el servidor (puerto por defecto 8000)
python main.py
```

Alternativa con Uvicorn directamente:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Interfaz web y documentación:

- **Interfaz web:** http://127.0.0.1:8000/
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| `GET` | `/` | Interfaz web para extraer contenido |
| `GET` | `/health` | Healthcheck del servicio |
| `GET` | `/api/v1/extract?url=<URL>` | Extrae el contenido principal de una página |

### Ejemplo

```bash
curl "http://127.0.0.1:8000/api/v1/extract?url=https://example.com"
```

## Despliegue en Railway

1. Conecta este repositorio a un nuevo proyecto en Railway.
2. Railway detectará `requirements.txt` y el `Procfile` (Nixpacks).
3. La variable `PORT` la inyecta Railway automáticamente; el `Procfile` la usa con `$PORT`.

No es necesario fijar el puerto manualmente en el código de producción: el comando de arranque es:

```text
uvicorn main:app --host 0.0.0.0 --port $PORT
```

## Estructura del proyecto

```text
.
├── main.py                 # Aplicación FastAPI y rutas
├── static/                 # Interfaz web (HTML, CSS, JS)
├── services/
│   └── scraper.py          # Lógica de descarga y extracción (Trafilatura)
├── schemas/
│   └── responses.py        # Modelos Pydantic de respuesta
├── requirements.txt
├── Procfile
└── README.md
```

## Convención de commits

Este repositorio utiliza **[Conventional Commits](https://www.conventionalcommits.org/)** para mantener un historial de Git legible y automatizable (por ejemplo: `feat:`, `fix:`, `docs:`, `chore:`).
