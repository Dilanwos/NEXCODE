from flask import Blueprint, current_app, jsonify, request
from app.services.ai_service import OllamaConfigurationError, analyze_code

analyzer_bp = Blueprint("analyzer", __name__, url_prefix="/api")

ALLOWED_MODES = {"diagnosis", "review", "security", "architecture"}
MAX_CODE_CHARS = 60_000
MAX_CONTEXT_CHARS = 5_000


@analyzer_bp.get("/status")
def status():
    """Report local Ollama availability without running an inference."""
    import json
    from urllib.error import URLError
    from urllib.request import urlopen

    base_url = current_app.config["OLLAMA_BASE_URL"]
    model = current_app.config["OLLAMA_MODEL"]
    try:
        with urlopen(f"{base_url}/api/tags", timeout=5) as response:
            data = json.loads(response.read().decode("utf-8"))
        installed = [item.get("name", "") for item in data.get("models", [])]
        model_available = model in installed
        return jsonify({
            "provider": "Ollama",
            "connected": True,
            "model": model,
            "model_available": model_available,
            "installed_models": installed,
        })
    except (URLError, TimeoutError, ValueError):
        return jsonify({
            "provider": "Ollama",
            "connected": False,
            "model": model,
            "model_available": False,
            "error": "No se pudo conectar con Ollama en la dirección configurada.",
        }), 503


@analyzer_bp.post("/precheck")
def precheck():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "El cuerpo de la solicitud debe ser un objeto JSON válido."}), 400
    code = payload.get("code", "")
    language = payload.get("language", "unknown")

    if not isinstance(code, str) or not code.strip():
        return jsonify({"error": "Agrega código antes de iniciar el análisis."}), 400
    if len(code) > MAX_CODE_CHARS:
        return jsonify({"error": "El código supera el límite de 60.000 caracteres."}), 413

    lines = code.splitlines()
    findings = []
    checks = [
        ("TODO pendiente", "TODO", "Revisa si este pendiente sigue siendo necesario.", "info"),
        ("Uso de console.log", "console.log(", "Retira registros de depuración que no deban llegar a producción.", "warning"),
        ("Uso de eval()", "eval(", "eval() puede ejecutar contenido dinámico; revisa si existe una alternativa segura.", "critical"),
        ("Uso de innerHTML", "innerHTML", "Comprueba que el contenido asignado no incluya datos no confiables.", "warning"),
        ("Uso de debug=True", "debug=True", "No habilites el modo debug en un entorno de producción.", "critical"),
    ]

    for title, token, explanation, severity in checks:
        count = code.count(token)
        if count:
            findings.append({
                "title": title, "detail": explanation,
                "severity": severity, "count": count
            })

    return jsonify({
        "language": language, "lines": len(lines),
        "characters": len(code), "findings": findings,
        "notice": "Comprobación local básica. No sustituye una auditoría ni un análisis con IA."
    })


@analyzer_bp.post("/analyze")
def analyze():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "El cuerpo de la solicitud debe ser un objeto JSON válido."}), 400
    code = payload.get("code", "")
    language = payload.get("language", "unknown")
    mode = payload.get("mode", "review")
    context = payload.get("context", "")

    if not isinstance(code, str) or not code.strip():
        return jsonify({"error": "Agrega código antes de iniciar el análisis con IA."}), 400
    if len(code) > MAX_CODE_CHARS:
        return jsonify({"error": "El código supera el límite de 60.000 caracteres."}), 413
    if not isinstance(language, str) or len(language) > 40:
        return jsonify({"error": "El lenguaje indicado no es válido."}), 400
    if mode not in ALLOWED_MODES:
        return jsonify({"error": "El tipo de análisis seleccionado no es válido."}), 400
    if not isinstance(context, str) or len(context) > MAX_CONTEXT_CHARS:
        return jsonify({"error": "El contexto adicional supera el límite de 5.000 caracteres."}), 400

    try:
        result = analyze_code(
            base_url=current_app.config["OLLAMA_BASE_URL"],
            model=current_app.config["OLLAMA_MODEL"],
            timeout=current_app.config["OLLAMA_TIMEOUT"],
            code=code,
            language=language,
            mode=mode,
            context=context,
        )
    except OllamaConfigurationError as exc:
        return jsonify({"error": str(exc)}), 503
    except RuntimeError as exc:
        return jsonify({"error": str(exc)}), 502
    except Exception:
        current_app.logger.exception("Unexpected error during local AI analysis")
        return jsonify({"error": "Ocurrió un error inesperado al analizar el código."}), 500

    return jsonify({
        "analysis": result,
        "model": current_app.config["OLLAMA_MODEL"],
        "provider": "Ollama local",
        "notice": "Análisis generado localmente con Ollama. Revisa las recomendaciones antes de aplicarlas; no se modificó ningún archivo."
    })
