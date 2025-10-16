import torch
import logging
from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline

logger = logging.getLogger("uvicorn.error")

MODEL_NAME = "briefme-io/legal_document_classifier"
SUMMARIZER_MODEL = "facebook/bart-large-cnn"


def load_models():
    """
    Load classification and summarization models and return them.
    Returns:
        model: AutoModelForSequenceClassification
        tokenizer: AutoTokenizer
        summarizer: Hugging Face summarization pipeline
        device: "cuda" or "cpu"
    """
    try:
        device = "cuda" if torch.cuda.is_available() else "cpu"
        logger.info(f"Loading models on device: {device}")

        # Load tokenizer and classification model
        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)
        if device == "cuda":
            model.to("cuda")

        # Load summarizer pipeline
        device_flag = 0 if device == "cuda" else -1
        summarizer = pipeline("summarization", model=SUMMARIZER_MODEL, device=device_flag)

        logger.info("✅ Models loaded successfully.")
        return model, tokenizer, summarizer, device

    except Exception as e:
        logger.exception("Failed to load models: %s", e)
        return None, None, None, "cpu"
