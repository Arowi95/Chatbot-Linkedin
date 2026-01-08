from agents import LinkedInCopyAgent, ImagePromptAgent
from image_agent import ImageGenAgent
from quality_guard import QualityGuardAgent
from exporter import Exporter

class Orchestrator:
    def __init__(self, llm=None, max_retries=2):
        self.text_agent = LinkedInCopyAgent(llm=llm)
        self.image_prompt_agent = ImagePromptAgent(llm=llm)
        self.image_agent = ImageGenAgent()
        self.guard = QualityGuardAgent(llm=llm)
        self.exporter = Exporter()
        self.max_retries = max_retries

    def generate_and_package(self, payload: dict) -> dict:
        post = self.text_agent.generate(payload)
        image_prompt = self.image_prompt_agent.generate_prompt(post)

        attempts = 0
        while attempts <= self.max_retries:
            review = self.guard.review(post, image_prompt)

            if review["status"] == "pass":
                final_prompt = review["prompt"]
                image_path = self.image_agent.generate(final_prompt)
                break

            image_prompt = review["prompt"]
            attempts += 1
        else:
            final_prompt = image_prompt
            image_path = self.image_agent.generate(final_prompt)

        metadata = {
            "tema": payload["tema"],
            "audiencia": payload["audiencia"],
            "objetivo": payload["objetivo"],
            "tono": payload["tono"],
            "idioma": payload["idioma"],
            "perfil": payload.get("perfil"),
            "image_prompt": final_prompt,
            "image_model": "sdxl-turbo",
            "retries": attempts
        }

        zip_path = self.exporter.export(
            post_text=post,
            image_path=image_path,
            metadata=metadata
        )

        return {
            "post": post,
            "image_path": image_path,
            "image_prompt": final_prompt,
            "zip_path": zip_path,
            "retries": attempts
        }
