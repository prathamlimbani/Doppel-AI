# model.py - lightweight wrapper for story generation (GPT-2 stub)
from transformers import pipeline

class StoryGenerator:
    def __init__(self, model_name="gpt2"):
        self.generator = pipeline("text-generation", model=model_name)

    def generate(self, prompt, max_length=150):
        out = self.generator(prompt, max_length=max_length, num_return_sequences=1)
        return out[0]['generated_text']

if __name__ == "__main__":
    g = StoryGenerator()
    print(g.generate("Once upon a time,"))