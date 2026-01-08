import json
import zipfile
import os
from datetime import datetime
from pathlib import Path
import uuid
import shutil

class Exporter:
    def __init__(self, output_dir="outputs/packages"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def export(
        self,
        post_text: str,
        image_path: str,
        metadata: dict
    ) -> str:
        package_id = uuid.uuid4().hex
        package_dir = self.output_dir / package_id
        package_dir.mkdir()

        # 1. Guardar post
        post_file = package_dir / "linkedin_post.txt"
        post_file.write_text(post_text, encoding="utf-8")

        # 2. Copiar imagen
        image_dest = package_dir / "image.png"
        shutil.copy(image_path, image_dest)

        # 3. Guardar metadata
        metadata["timestamp"] = datetime.utcnow().isoformat()
        metadata_file = package_dir / "metadata.json"
        metadata_file.write_text(
            json.dumps(metadata, indent=2, ensure_ascii=False),
            encoding="utf-8"
        )

        # 4. Crear ZIP
        zip_path = self.output_dir / f"{package_id}.zip"
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
            zipf.write(post_file, arcname="linkedin_post.txt")
            zipf.write(image_dest, arcname="image.png")
            zipf.write(metadata_file, arcname="metadata.json")

        # Limpieza del directorio temporal
        shutil.rmtree(package_dir)

        return str(zip_path)
