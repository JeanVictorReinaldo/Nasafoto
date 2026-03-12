const form = document.getElementById("apod-form");
const birthdateInput = document.getElementById("birthdate");
const submitBtn = document.getElementById("submit-btn");
const feedback = document.getElementById("feedback");

const resultSection = document.getElementById("result");
const apodImage = document.getElementById("apod-image");
const apodVideo = document.getElementById("apod-video");
const apodTitle = document.getElementById("apod-title");
const apodDate = document.getElementById("apod-date");
const apodDescription = document.getElementById("apod-description");

// Defina aqui a URL do backend (ajuste se rodar em outra porta/host)
const API_BASE_URL = "http://127.0.0.1:8000";

// Limitar data máxima para hoje
const today = new Date().toISOString().split("T")[0];
birthdateInput.max = today;

function setFeedback(message, type = "info") {
  feedback.textContent = message;
  feedback.classList.remove("hidden", "info", "error", "success");
  feedback.classList.add(type);
}

function clearFeedback() {
  feedback.textContent = "";
  feedback.classList.add("hidden");
  feedback.classList.remove("info", "error", "success");
}

function showResult(data) {
  // Título, data e descrição
  apodTitle.textContent = data.title || "Imagem do Dia da NASA";
  apodDate.textContent = data.date
    ? new Date(data.date).toLocaleDateString("pt-BR")
    : "";
  apodDescription.textContent = data.explanation || "";

  // Imagem ou vídeo
  apodImage.classList.add("hidden");
  apodVideo.classList.add("hidden");

  if (data.media_type === "video") {
    apodVideo.src = data.url || "";
    apodVideo.classList.remove("hidden");
  } else {
    apodImage.src = data.hdurl || data.url || "";
    apodImage.alt = data.title || "Imagem do Dia da NASA";
    apodImage.classList.remove("hidden");
    apodVideo.src = "";
  }

  resultSection.classList.remove("hidden");
}

function clearResult() {
  apodTitle.textContent = "";
  apodDate.textContent = "";
  apodDescription.textContent = "";
  apodImage.src = "";
  apodVideo.src = "";
  apodImage.classList.add("hidden");
  apodVideo.classList.add("hidden");
  resultSection.classList.add("hidden");
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const date = birthdateInput.value;
  if (!date) {
    setFeedback("Por favor, selecione uma data de nascimento.", "error");
    return;
  }

  clearFeedback();
  setFeedback("Buscando a sua foto na NASA...", "info");
  submitBtn.disabled = true;

  try {
    const url = `${API_BASE_URL}/apod?date=${encodeURIComponent(date)}`;
    const response = await fetch(url);

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      const detail = errorData.detail || "Erro ao buscar dados da NASA.";
      throw new Error(detail);
    }

    const data = await response.json();
    clearFeedback();
    setFeedback("Foto encontrada! 🚀", "success");
    showResult(data);
  } catch (error) {
    console.error(error);
    clearResult();
    const msg =
      error.message === "Not Found"
        ? "Não foi possível encontrar uma imagem para essa data na API da NASA."
        : error.message || "Ocorreu um erro inesperado.";
    setFeedback(msg, "error");
  } finally {
    submitBtn.disabled = false;
  }
});

