# Generé mi imagen de perfil con IA. Tardé 10 minutos. Aquí está el código.

Llevo semanas usando herramientas de IA para crear contenido: imágenes, textos, audio. Pero siempre desde interfaces visuales. Haces clic aquí, ajustas un parámetro allá, y esperas.

Esta semana quise probar otra cosa: ¿puedo hacer lo mismo desde un script de Python? ¿Sin interfaz gráfica, sin botones, solo código que habla directamente con la IA?

Sí. Y fue más fácil de lo que esperaba.

---

## Lo que necesitaba

Quería una imagen de perfil para esta newsletter. Algo que representara la idea detrás de *Sin Manual*: alguien que experimenta con IA sin ser desarrollador, que hace preguntas, que aprende haciendo.

Podría haber buscado algo en Unsplash. Podría haberla generado en ChatGPT arrastrando sliders. Pero quería documentar el proceso completo, código incluido.

---

## La herramienta: fal.ai

[fal.ai](https://fal.ai) da acceso a modelos de generación de imágenes por API. El modelo que usé se llama FLUX.1 dev, uno de los mejores disponibles ahora mismo para generar imágenes a partir de texto.

"Por API" significa: en lugar de usar una web, mandas una instrucción desde tu código y el modelo te devuelve la imagen. Sin clics, sin esperas manuales.

---

## El código (menos de 30 líneas)

```python
import os
import fal_client
import httpx
from pathlib import Path

FAL_KEY = "tu-clave-aqui"  # Obtén la tuya en fal.ai/dashboard
os.environ["FAL_KEY"] = FAL_KEY

# Aquí describes la imagen que quieres (en inglés funciona mejor)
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
            "image_size": "square_hd",       # cuadrado, alta resolución
            "num_inference_steps": 28,        # más pasos = más calidad
            "guidance_scale": 3.5,            # qué tanto sigue el prompt al pie de la letra
            "num_images": 1,
        },
    )

    url = resultado["images"][0]["url"]
    print(f"Generada: {url}")

    with httpx.Client() as client:
        respuesta = client.get(url)
        Path(nombre_archivo).write_bytes(respuesta.content)

    print(f"Guardada: {nombre_archivo}")

generar_imagen(PROMPT, "mi_imagen.png")
```

Para ejecutarlo, instala las dos librerías:

```
pip install fal-client httpx
```

Necesitas una cuenta en fal.ai para obtener tu API key. Tienen créditos gratuitos al registrarte.

---

## El resultado

Este fue el resultado en mi primer intento, sin retoques:

*(imagen aquí)*

Mejor de lo que esperaba. El estilo flat design salió limpio, la paleta de colores funciona, y la figura con interrogantes sobre la cabeza es exactamente lo que quería transmitir.

---

## Lo que no funcionó

El prompt en español generó resultados peores. Los modelos de imagen están entrenados principalmente en inglés, así que si quieres resultados consistentes, la descripción tiene que ir en inglés.

También intenté poner texto en la imagen. Quería que apareciera "Sin Manual" como parte del diseño. Mal resultado: los modelos de imagen son malos generando texto legible dentro de imágenes. Es una limitación conocida, no específica de FLUX.

Y la primera imagen no fue la buena. Generé cuatro versiones antes de quedarme con una. El proceso es iterativo, no mágico.

---

## Por qué vale la pena molestarse con el código

No hace falta ser programador para hacer esto. El script básicamente dice: describe lo que quieres, espera unos segundos, descarga el resultado. Lo complicado lo hace el modelo.

Lo que cambia cuando usas código es el control. Puedes generar 20 variaciones en segundos, o meter la generación de imágenes dentro de un proceso más largo. Eso lo vemos en el próximo artículo.

---

## El código en GitHub

El código de esta newsletter está en GitHub para que lo uses como punto de partida.

[github.com/sinmanual/sin-manual](https://github.com/sinmanual/sin-manual) *(disponible en breve)*

Si probaste el script y tienes preguntas, o si algo no funcionó como esperabas, responde a este correo. Leo todo.

Pablo

---

*Sin Manual es una newsletter sobre experimentos con IA. Sin código previo necesario. Si alguien que conoces debería leerla, reenvíasela.*
