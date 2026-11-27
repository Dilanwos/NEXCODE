# NEXCODE v1.2.1

**AI Software Engineering Assistant**  
*Understand. Diagnose. Engineer.*

NEXCODE es una aplicación web Flask para diagnóstico, revisión y análisis de código. Esta versión sustituye OpenAI API por **Ollama local**: las solicitudes de análisis se procesan en el equipo del usuario.

## Funcionalidades

- Dashboard responsive.
- Editor para pegar código y cargar archivos de código/texto de hasta 2 MB.
- Pre-check local determinista con reglas sencillas.
- Análisis local con IA mediante cuatro modos: diagnóstico, code review, seguridad y arquitectura.
- Contexto adicional opcional.
- Comprobación del estado de Ollama mediante `GET /api/status`.
- El análisis es consultivo: NEXCODE no modifica archivos ni ejecuta el código recibido.

## Requisitos

- Windows 10/11 (también puede adaptarse a otros sistemas).
- Python 3.10 o superior.
- Ollama instalado y ejecutándose.
- Modelo `qwen2.5-coder:7b` descargado (u otro modelo compatible de Ollama).

## Preparar Ollama

Instala Ollama desde https://ollama.com/download/windows y, en PowerShell, ejecuta:

```powershell
ollama pull qwen2.5-coder:7b
ollama list
```

Ollama debe permanecer abierto mientras utilizas el análisis IA de NEXCODE. Su API local predeterminada es `http://127.0.0.1:11434`.

## Instalación en Windows (PowerShell)

Desde la carpeta del proyecto:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Abre `.env`. Comprueba que `OLLAMA_MODEL` coincide exactamente con el modelo que descargaste. Genera una clave secreta con `python -c "import secrets; print(secrets.token_hex(32))"` y reemplaza `FLASK_SECRET_KEY`. Para una demostración local puedes dejar `FLASK_DEBUG=false`; no necesitas una API key de OpenAI.

Después ejecuta:

```powershell
python app.py
```

Abre `http://127.0.0.1:5000`.

## Configuración

- `OLLAMA_BASE_URL`: dirección de la API local de Ollama. Predeterminado: `http://127.0.0.1:11434`.
- `OLLAMA_MODEL`: nombre del modelo instalado. Predeterminado: `qwen2.5-coder:7b`.
- `OLLAMA_TIMEOUT`: tiempo máximo de espera por análisis, en segundos. Predeterminado: `180`.
- `FLASK_SECRET_KEY`: clave de sesión de Flask; reemplázala por una cadena aleatoria en entornos persistentes.
- `FLASK_DEBUG`: usa `true` solo en desarrollo local. En producción debe estar desactivado.

## Estructura

```text
NEXCODE/
├── app.py
├── config.py
├── app/
│   ├── __init__.py
│   ├── routes/
│   │   └── analyzer.py
│   └── services/
│       └── ai_service.py
├── templates/
│   └── index.html
├── static/
│   ├── css/styles.css
│   └── js/app.js
├── .env.example
├── .gitignore
└── requirements.txt
```

## Endpoints

- `GET /`: dashboard.
- `GET /api/status`: comprueba conexión con Ollama y disponibilidad del modelo configurado.
- `POST /api/precheck`: comprobaciones locales deterministas.
- `POST /api/analyze`: análisis mediante Ollama local.

## Límites y seguridad

- El código se envía al servicio local de Ollama configurado. Con la configuración predeterminada, el análisis se realiza en `127.0.0.1`; NEXCODE no envía el código a OpenAI.
- No pegues contraseñas, tokens, claves privadas ni datos sensibles en el editor.
- Los resultados son recomendaciones generadas por IA; revísalos antes de aplicarlos.
- NEXCODE no ejecuta código, no modifica el proyecto y no confirma que las pruebas hayan pasado.
- El límite de código por análisis es 60.000 caracteres; el contexto adicional admite hasta 5.000 caracteres.
- El modelo puede consumir RAM/VRAM y tardar en responder según el hardware y el tamaño del contexto.
- Antes de desplegar públicamente, añade autenticación, protección CSRF donde corresponda, rate limiting y controles de abuso. No expongas el puerto de Ollama a redes no confiables. El servidor de desarrollo de Flask no es para producción.

## Prueba rápida

1. Inicia Ollama y comprueba `ollama list`.
2. Ejecuta NEXCODE y abre `http://127.0.0.1:5000/api/status`; `connected` y `model_available` deberían ser `true`.
3. En el dashboard, pega código Python y ejecuta `Analyze with local AI`.
4. Envía una petición vacía: el servidor debe responder HTTP 400.
5. Cierra Ollama y consulta `/api/status`: debe indicar que el motor local no está disponible.

## Versiones

- `1.0.0`: dashboard y pre-check local.
- `1.1.0`: integración inicial con OpenAI Responses API.
- `1.2.0`: integración local con Ollama; elimina la dependencia de OpenAI API.
- `1.2.1`: limpieza del paquete, validación de solicitudes y ajustes de presentación.
