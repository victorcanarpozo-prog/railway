const form = document.getElementById("extract-form");
const urlInput = document.getElementById("url-input");
const submitBtn = document.getElementById("submit-btn");
const errorAlert = document.getElementById("error-alert");
const resultsSection = document.getElementById("results");
const resultTitle = document.getElementById("result-title");
const resultUrl = document.getElementById("result-url");
const resultLength = document.getElementById("result-length");
const resultContent = document.getElementById("result-content");

function hideError() {
  errorAlert.classList.remove("visible");
  errorAlert.textContent = "";
}

function showError(message) {
  errorAlert.textContent = message;
  errorAlert.classList.add("visible");
}

function hideResults() {
  resultsSection.classList.remove("visible");
}

function showResults(data) {
  resultTitle.textContent = data.title || "(Sin título)";
  resultUrl.textContent = data.url;
  resultLength.textContent = data.text_length.toLocaleString("es");
  resultContent.textContent = data.content;
  resultsSection.classList.add("visible");
}

function setLoading(loading) {
  submitBtn.disabled = loading;
  if (loading) {
    submitBtn.innerHTML = '<span class="spinner"></span>Extrayendo…';
  } else {
    submitBtn.textContent = "Extraer contenido";
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  hideError();
  hideResults();

  const url = urlInput.value.trim();
  if (!url) {
    showError("Introduce una URL válida.");
    return;
  }

  setLoading(true);

  try {
    const params = new URLSearchParams({ url });
    const response = await fetch(`/api/v1/extract?${params}`);

    if (!response.ok) {
      const body = await response.json().catch(() => ({}));
      const detail = body.detail;
      const message = Array.isArray(detail)
        ? detail.map((d) => d.msg || d).join(", ")
        : detail || `Error ${response.status}`;
      showError(message);
      return;
    }

    const data = await response.json();
    showResults(data);
  } catch {
    showError("No se pudo conectar con el servidor. ¿Está en ejecución?");
  } finally {
    setLoading(false);
  }
});

fetch("/health")
  .then((r) => r.json())
  .then((data) => {
    const badge = document.getElementById("status-badge");
    if (data.status === "ok") {
      badge.textContent = "API en línea";
    }
  })
  .catch(() => {
    document.getElementById("status-badge").textContent = "API sin conexión";
    document.querySelector(".badge").style.borderColor = "rgba(239, 68, 68, 0.4)";
    document.querySelector(".badge").style.color = "#fca5a5";
    document.querySelector(".badge").style.background = "rgba(239, 68, 68, 0.12)";
  });
