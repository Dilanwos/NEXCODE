const codeInput = document.getElementById("codeInput");
const lineNumbers = document.getElementById("lineNumbers");
const codeStats = document.getElementById("codeStats");
const language = document.getElementById("language");
const fileInput = document.getElementById("fileInput");
const fileName = document.getElementById("fileName");
const results = document.getElementById("results");

function updateEditorStats() {
  const code = codeInput.value;
  const lines = code.length ? code.split("\n").length : 0;
  lineNumbers.textContent = lines ? Array.from({length: lines}, (_, i) => i + 1).join("\n") : "1";
  codeStats.textContent = `${lines} lines  ·  ${code.length} characters`;
}
codeInput.addEventListener("input", updateEditorStats);

language.addEventListener("change", () => {
  const extensions = {python:"py", javascript:"js", typescript:"ts", html:"html", css:"css", sql:"sql", other:"txt"};
  fileName.textContent = `untitled.${extensions[language.value]}`;
});

fileInput.addEventListener("change", async () => {
  const file = fileInput.files[0];
  if (!file) return;
  if (file.size > 2 * 1024 * 1024) {
    showError("El archivo supera el límite de 2 MB.");
    fileInput.value = "";
    return;
  }
  try {
    codeInput.value = await file.text();
  } catch (error) {
    showError("No se pudo leer el archivo seleccionado.");
    fileInput.value = "";
    return;
  }
  fileName.textContent = file.name;
  const ext = file.name.split(".").pop().toLowerCase();
  const map = {py:"python", js:"javascript", ts:"typescript", html:"html", css:"css", sql:"sql"};
  if (map[ext]) language.value = map[ext];
  updateEditorStats();
  results.hidden = true;
});

function showError(message) {
  results.hidden = false;
  document.getElementById("resultSummary").textContent = message;
  document.getElementById("findingList").innerHTML = "";
  document.getElementById("resultDisclaimer").textContent = "";
  results.scrollIntoView({behavior:"smooth", block:"nearest"});
}

document.getElementById("precheckButton").addEventListener("click", async () => {
  const button = document.getElementById("precheckButton");
  const original = button.innerHTML;
  button.disabled = true;
  button.textContent = "Checking...";
  try {
    const response = await fetch("/api/precheck", {
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body:JSON.stringify({code:codeInput.value, language:language.value})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "No se pudo completar la comprobación.");
    document.getElementById("resultSummary").innerHTML =
      `<span>${data.lines} LINES</span><span>${data.characters} CHARACTERS</span><span>${data.findings.length} SIGNALS</span>`;
    const list = document.getElementById("findingList");
    list.innerHTML = "";
    if (!data.findings.length) {
      list.innerHTML = '<div class="empty-state">No se detectaron señales en las reglas básicas disponibles.</div>';
    } else {
      data.findings.forEach(item => {
        const row = document.createElement("div");
        row.className = "finding";
        const mark = document.createElement("span");
        mark.className = `finding-mark ${item.severity}`;
        const body = document.createElement("div");
        const title = document.createElement("strong");
        title.textContent = item.title;
        const detail = document.createElement("p");
        detail.textContent = item.detail;
        body.append(title, detail);
        const count = document.createElement("span");
        count.className = "finding-count";
        count.textContent = `${item.count} occurrence(s)`;
        row.append(mark, body, count);
        list.append(row);
      });
    }
    document.getElementById("resultDisclaimer").textContent = data.notice;
    results.hidden = false;
    results.scrollIntoView({behavior:"smooth", block:"nearest"});
  } catch (error) {
    showError(error.message);
  } finally {
    button.disabled = false;
    button.innerHTML = original;
  }
});


document.getElementById("analyzeButton").addEventListener("click", async () => {
  const button = document.getElementById("analyzeButton");
  const original = button.innerHTML;
  const code = codeInput.value;
  const aiResults = document.getElementById("aiResults");
  const aiReport = document.getElementById("aiReport");

  if (!code.trim()) {
    aiResults.hidden = false;
    aiReport.textContent = "Agrega código antes de iniciar el análisis con IA.";
    return;
  }

  button.disabled = true;
  button.textContent = "Analyzing...";
  aiResults.hidden = false;
  aiReport.textContent = "NEXCODE está analizando el código con Ollama local. Esto puede tardar unos segundos...";
  document.getElementById("aiDisclaimer").textContent = "";

  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        code,
        language: language.value,
        mode: document.getElementById("analysisMode").value,
        context: document.getElementById("analysisContext").value
      })
    });
    let data;
    try {
      data = await response.json();
    } catch {
      throw new Error("El servidor devolvió una respuesta no válida. Revisa la terminal de Flask.");
    }
    if (!response.ok) throw new Error(data.error || "No se pudo completar el análisis.");
    aiReport.textContent = data.analysis;
    document.getElementById("aiDisclaimer").textContent =
      `${data.notice} Motor: ${data.provider || 'Ollama local'}. Modelo: ${data.model}.`;
  } catch (error) {
    aiReport.textContent = error.message;
  } finally {
    button.disabled = false;
    button.innerHTML = original;
  }
});

document.getElementById("mobileMenu").addEventListener("click", () => {
  document.getElementById("sidebar").classList.toggle("open");
});

document.querySelectorAll(".nav-item, .brand").forEach(link => {
  link.addEventListener("click", () => document.getElementById("sidebar").classList.remove("open"));
});

updateEditorStats();
