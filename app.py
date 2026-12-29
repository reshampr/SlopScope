import gradio as gr
import torch
from transformers import AutoModelForImageClassification, AutoProcessor

try:
    import spaces
except ImportError:
    spaces = None

MODEL_DIR = "model"

processor = AutoProcessor.from_pretrained(MODEL_DIR)
model = AutoModelForImageClassification.from_pretrained(MODEL_DIR)
model.eval()


def _gpu(fn):
    if spaces is None:
        return fn
    return spaces.GPU(fn)


@_gpu
def classify(image):
    if image is None:
        return {"Real": 0.0, "AI": 0.0}, "Upload an image."

    if torch.cuda.is_available():
        device = "cuda"
    elif torch.backends.mps.is_available():
        device = "mps"
    else:
        device = "cpu"
    model.to(device)

    inputs = processor(images=image.convert("RGB"), return_tensors="pt")
    inputs = {key: value.to(device) for key, value in inputs.items()}

    with torch.no_grad():
        probs = torch.softmax(model(**inputs).logits, dim=-1)[0]

    label = "AI" if int(probs.argmax()) == 1 else "Real"
    return {"Real": float(probs[0]), "AI": float(probs[1])}, label


demo = gr.Interface(
    fn=classify,
    inputs=gr.Image(type="pil", label="Image"),
    outputs=[
        gr.Label(label="Scores"),
        gr.Textbox(label="Prediction"),
    ],
    title="AI image detector",
    description="Upload an image. The model predicts Real or AI.",
)


if __name__ == "__main__":
    demo.launch()
