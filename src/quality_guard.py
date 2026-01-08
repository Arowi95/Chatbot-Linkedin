# src/quality_guard.py
from langchain import PromptTemplate, LLMChain

class QualityGuardAgent:
    def __init__(self, llm):
        self.template = PromptTemplate(
            input_variables=["post", "image_prompt"],
            template=(
                "You are a critical AI quality reviewer.\n\n"
                "Evaluate whether the IMAGE PROMPT correctly represents the core idea "
                "and message of the LinkedIn post.\n\n"
                "Post:\n\"\"\"\n{post}\n\"\"\"\n\n"
                "Image prompt:\n\"\"\"\n{image_prompt}\n\"\"\"\n\n"
                "Rules:\n"
                "- If the image prompt clearly represents the post, respond with:\n"
                "PASS\n"
                "- If the image prompt is vague, generic, misleading or misaligned, respond with:\n"
                "FAIL: <provide an improved image prompt in English>\n\n"
                "Do NOT explain your reasoning."
            )
        )
        self.chain = LLMChain(llm=llm, prompt=self.template)

    def review(self, post: str, image_prompt: str) -> dict:
        result = self.chain.run({
            "post": post,
            "image_prompt": image_prompt
        }).strip()

        if result.startswith("PASS"):
            return {"status": "pass", "prompt": image_prompt}

        if result.startswith("FAIL"):
            improved_prompt = result.replace("FAIL:", "").strip()
            return {"status": "fail", "prompt": improved_prompt}

        # fallback defensivo
        return {"status": "pass", "prompt": image_prompt}
