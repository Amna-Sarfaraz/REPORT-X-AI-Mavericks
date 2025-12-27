import openai

class ChatEngine:
    def __init__(self, api_key):
        openai.api_key = api_key

    def ask(self, prompt, max_tokens=300):
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=max_tokens,
            temperature=0.5
        )
        return response.choices[0].text.strip()
