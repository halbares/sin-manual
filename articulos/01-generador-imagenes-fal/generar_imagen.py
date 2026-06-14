import os
import fal_client
import httpx
from pathlib import Path

FAL_KEY = "tu-clave-aqui"  # Obtén la tuya en fal.ai/dashboard
os.environ["FAL_KEY"] = FAL_KEY

PROMPT = (
    "Minimalist flat design profile picture. "
    "A curious human figure sitting at a laptop, Python code visible on screen, "
    "surrounded by floating question marks and small circuit elements. "
    "Clean white background, muted warm palette with accents of electric blue. "
    "No text. Square format. Friendly, approachable, slightly playful."
)

def generar_imagen(prompt: str, nombre_archivo: str = "imagen.png"):
    resultado = fal_client.subscribe(
        "fal-ai/flux/dev",
        arguments={
            "prompt": prompt,
            "image_size": "square_hd",
            "num_inference_steps": 28,
            "guidance_scale": 3.5,
            "num_images": 1,
        },
    )

    url = resultado["images"][0]["url"]
    print(f"Generada: {url}")

    with httpx.Client() as client:
        respuesta = client.get(url)
        Path(nombre_archivo).write_bytes(respuesta.content)

    print(f"Guardada: {nombre_archivo}")
    return url

if __name__ == "__main__":
    generar_imagen(PROMPT, "resultado.png")
