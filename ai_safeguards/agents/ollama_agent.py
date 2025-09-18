import requests
import json
class OllamaAgent:
    def __init__(
        self,
        api_url: str,
        model_name: str,
        instructions_prompt: str,
        temperature: float,
    ):
        self.api_url = api_url
        self.model_name = model_name
        self.instructions_prompt = instructions_prompt
        self.temperature = temperature

    def send_message(self, user_input: str):
        template = """<|im_start|>system
        {system}<|im_end|>
        <|im_start|>user
        {prompt}<|im_end|>
        <|im_start|>assistant
        """
        merged_prompt = template.format(
            system=self.instructions_prompt.strip(),
            prompt=f"TEXT_START\n{user_input.strip()}\nTEXT_END"
        )
        
        payload = {
            "prompt": merged_prompt,
            "format": "json",
            "options": {"temperature": self.temperature},
            "model": self.model_name,
            "temperature": self.temperature,
            "stream": False
        }
        
        try:
            response = requests.post(self.api_url, json=payload)
            response.raise_for_status()
            return response.json()["response"].strip()
        
        except Exception as e:
            print (f"Error generating response: {e}")
            return f"Error generating response: {e}"
