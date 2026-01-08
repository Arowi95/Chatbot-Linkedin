# src/image_agent.py
import torch
from diffusers import StableDiffusionXLPipeline
from PIL import Image
import uuid
import os

class ImageGenAgent:
    def __init__(
        self,
        model_id="stabilityai/sdxl-turbo",
        device=None,
        output_dir="outputs/images"
    ):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

        self.pipe = StableDiffusionXLPipeline.from_pretrained(
            model_id,
            torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
        )
        self.pipe.to(self.device)

    def generate(
        self,
        prompt: str,
        negative_prompt: str = "text, watermark, logo, low quality, blurry",
        width: int = 1024,
        height: int = 1024,
        steps: int = 4,
        guidance_scale: float = 0.0,
    ) -> str:
        """
        Genera una imagen y devuelve el path del archivo.
        """
        image = self.pipe(
            prompt=prompt,
            negative_prompt=negative_prompt,
            num_inference_steps=steps,
            guidance_scale=guidance_scale,
            width=width,
            height=height,
        ).images[0]

        filename = f"{uuid.uuid4().hex}.png"
        path = os.path.join(self.output_dir, filename)
        image.save(path)

        return path
