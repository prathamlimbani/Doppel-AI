# demo.py - simple demo that loads personality sample and generates a short story
import pandas as pd
from model import StoryGenerator

def personality_to_prompt(row):
    # Create a simple prompt using personality answers (placeholder)
    return f"Create a short story for a user with traits: {row.to_dict()}\nStory:"

def main():
    df = pd.read_csv("../data/sample_responses.csv")
    gen = StoryGenerator()
    for idx, row in df.iterrows():
        prompt = personality_to_prompt(row)
        story = gen.generate(prompt, max_length=120)
        print("=== Story for user", row['user_id'], "===\n", story, "\n")

if __name__ == "__main__":
    main()