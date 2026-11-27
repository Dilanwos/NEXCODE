# NEXCODE v1.2.1

**AI Software Engineering Assistant**  
*Understand. Diagnose. Engineer.*

NEXCODE es una aplicación web desarrollada con Flask para el diagnóstico, revisión y análisis de código. Integra inteligencia artificial local mediante **Ollama**, permitiendo procesar las solicitudes en el equipo del usuario sin depender de OpenAI API.

## Características principales

- Dashboard responsive.
- Editor para pegar código y cargar archivos de código o texto de hasta 2 MB.
- Pre-check local determinista mediante reglas sencillas.
- Análisis con IA local en cuatro modos:
  - Diagnóstico.
  - Code Review.
  - Seguridad.
  - Arquitectura.
- Contexto adicional opcional para orientar el análisis.
- Comprobación del estado de Ollama y disponibilidad del modelo.
- Backend Flask con endpoints para las diferentes operaciones.

**Importante:** NEXCODE es una herramienta consultiva. No ejecuta el código recibido, no modifica archivos y no aplica automáticamente las correcciones sugeridas.

---

## Requisitos del sistema

Antes de instalar NEXCODE, asegúrate de contar con:

- Windows 10 u 11.
- Python 3.10 o superior.
- Git (si deseas clonar el repositorio).
- Ollama instalado y ejecutándose.
- Modelo `qwen2.5-coder:7b` descargado o cualquier otro modelo compatible con Ollama.

## 1. Obtener el proyecto

Puedes obtener NEXCODE de dos maneras.

### Opción A. Clonar desde GitHub (recomendado)

Abre PowerShell y ejecuta:

```powershell
git clone https://github.com/Dilanwos/NEXCODE.git
```

Entra en la carpeta del proyecto:

```powershell
cd NEXCODE
```

### Opción B. Descargar como ZIP

1. Accede al repositorio: https://github.com/Dilanwos/NEXCODE
2. Pulsa el botón **Code**.
3. Selecciona **Download ZIP**.
4. Extrae el contenido del archivo.
5. Abre PowerShell dentro de la carpeta `NEXCODE`.

Ambas opciones proporcionan el código fuente necesario para ejecutar la aplicación.

---

## 2. Instalar y configurar Ollama

NEXCODE utiliza Ollama como motor de inteligencia artificial local.

Descarga e instala Ollama desde:

https://ollama.com/download/windows

Una vez instalado, abre PowerShell y descarga el modelo recomendado:

```powershell
ollama pull qwen2.5-coder:7b
```

Comprueba que el modelo esté disponible:

```powershell
ollama list
```

Ollama debe permanecer ejecutándose mientras utilizas las funciones de análisis con IA de NEXCODE.

La dirección predeterminada de su API local es:

```text
http://127.0.0.1:11434
```

---

## 3. Preparar el entorno de Python

Desde la carpeta raíz del proyecto, crea un entorno virtual:

```powershell
py -m venv .venv
```

Actívalo:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instala las dependencias:

```powershell
pip install -r requirements.txt
```

Si PowerShell bloquea la activación del entorno virtual, puedes utilizar esta alternativa:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

---

## 4. Configurar las variables de entorno

El repositorio incluye un archivo `.env.example` con las variables necesarias para configurar la aplicación.

Crea tu propio archivo `.env`:

```powershell
Copy-Item .env.example .env
```

Abre `.env` y revisa la configuración:

```env
OLLAMA_BASE_URL=http://127.0.0.1:11434
OLLAMA_MODEL=qwen2.5-coder:7b
OLLAMA_TIMEOUT=180

FLASK_SECRET_KEY=REEMPLAZAR_POR_UNA_CLAVE_SEGURA
FLASK_DEBUG=false
```

Genera una clave secreta propia:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Copia el resultado y reemplaza el valor de `FLASK_SECRET_KEY`.

**Importante:**
- Comprueba que `OLLAMA_MODEL` coincida con el modelo instalado.
- No compartas tu archivo `.env`.
- No necesitas una API key de OpenAI.
- No utilices una clave secreta de ejemplo en entornos persistentes.

---

## 5. Ejecutar NEXCODE

Comprueba que Ollama esté ejecutándose y que el modelo esté instalado.

Desde la carpeta del proyecto, ejecuta:

```powershell
python app.py
```

Cuando Flask inicie correctamente, abre el navegador y accede a:

http://127.0.0.1:5000

Ya puedes utilizar el dashboard de NEXCODE.

---

## 6. Comprobar la conexión con Ollama

NEXCODE dispone de un endpoint para consultar el estado del motor local.

Abre:

http://127.0.0.1:5000/api/status

Cuando todo esté configurado correctamente, los indicadores `connected` y `model_available` deberían devolver `true`.

Si Ollama no está disponible o el modelo no está instalado, el endpoint indicará el estado correspondiente.

---

## Funcionalidades y modos de análisis

### 1. Pre-check local

Realiza comprobaciones iniciales mediante reglas deterministas, sin depender de un modelo de inteligencia artificial.

### 2. Diagnóstico

Permite analizar fragmentos de código para identificar posibles errores y problemas de funcionamiento.

### 3. Code Review

Ofrece observaciones sobre la estructura, legibilidad y calidad del código.

### 4. Seguridad

Ayuda a identificar posibles riesgos y debilidades en el código analizado.

### 5. Arquitectura

Proporciona observaciones sobre la organización, estructura y diseño del software.

Los resultados son recomendaciones generadas por IA y deben ser revisados por el desarrollador antes de aplicarse.

---

## Arquitectura del proyecto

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
│   ├── css/
│   │   └── styles.css
│   └── js/
│       └── app.js
├── .env.example
├── .gitignore
└── requirements.txt
```

La aplicación utiliza una estructura modular que separa las rutas de análisis, los servicios de inteligencia artificial, la configuración y los recursos de interfaz.

## API y endpoints

| Método | Endpoint | Función |
|---|---|---|
| GET | `/` | Renderiza el dashboard. |
| GET | `/api/status` | Comprueba la conexión con Ollama y el modelo. |
| POST | `/api/precheck` | Ejecuta comprobaciones locales. |
| POST | `/api/analyze` | Procesa el análisis mediante Ollama. |

## Configuración disponible

| Variable | Descripción | Valor predeterminado |
|---|---|---|
| `OLLAMA_BASE_URL` | Dirección de la API de Ollama. | `http://127.0.0.1:11434` |
| `OLLAMA_MODEL` | Modelo utilizado para el análisis. | `qwen2.5-coder:7b` |
| `OLLAMA_TIMEOUT` | Tiempo máximo de espera. | `180` |
| `FLASK_SECRET_KEY` | Clave secreta de Flask. | Configuración personal |
| `FLASK_DEBUG` | Modo de depuración. | `false` |

## Límites y seguridad

- Los análisis se procesan mediante el servicio local de Ollama configurado. Con la configuración predeterminada, el código se envía a `127.0.0.1`, no a OpenAI.
- El límite de código por análisis es de 60.000 caracteres.
- El contexto adicional admite hasta 5.000 caracteres.
- Los archivos cargados pueden tener un tamaño máximo de 2 MB.
- No introduzcas contraseñas, tokens, claves privadas ni información sensible.
- NEXCODE no ejecuta el código ni modifica los archivos del proyecto.
- Los resultados de IA no garantizan que el código esté libre de errores o vulnerabilidades.
- El consumo de recursos y el tiempo de respuesta dependen del modelo, el hardware y el contexto enviado.

**Consideraciones para despliegue público:**

Antes de exponer la aplicación a internet, es necesario incorporar autenticación, protección CSRF donde corresponda, rate limiting y controles contra abuso. No expongas el puerto de Ollama a redes no confiables. El servidor de desarrollo de Flask no debe utilizarse en producción.

---

## Pruebas rápidas

Puedes realizar las siguientes comprobaciones para verificar el funcionamiento:

1. Inicia Ollama y comprueba los modelos instalados con `ollama list`.
2. Ejecuta NEXCODE.
3. Consulta `/api/status` y comprueba que `connected` y `model_available` sean `true`.
4. Introduce código Python en el dashboard y ejecuta un análisis con IA local.
5. Envía una petición vacía y comprueba que el servidor responda HTTP 400.
6. Cierra Ollama y consulta nuevamente `/api/status` para verificar que se detecte su indisponibilidad.

---

## Versiones

| Versión | Cambios |
|---|---|
| 1.0.0 | Dashboard y pre-check local. |
| 1.1.0 | Integración inicial con OpenAI Responses API. |
| 1.2.0 | Migración a Ollama local y eliminación de la dependencia de OpenAI API. |
| 1.2.1 | Limpieza del paquete, validación de solicitudes y ajustes de presentación. |

---

## Tecnologías utilizadas

- Python
- Flask
- Ollama
- Qwen2.5-Coder
- HTML5
- CSS3
- JavaScript
- API REST

---

**NEXCODE — Understand. Diagnose. Engineer.**

Un asistente de ingeniería de software que combina análisis determinista e inteligencia artificial local para apoyar el trabajo del desarrollador.