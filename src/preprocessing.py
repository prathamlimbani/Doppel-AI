import argparse
import pandas as pd
import pickle

def preprocess(df):
    # simple placeholder: save the dataframe as a pickle for model use
    df = df.copy()
    # Add basic feature engineering if needed
    return df

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    df = pd.read_csv(args.input)
    processed = preprocess(df)
    with open(args.output, "wb") as f:
        pickle.dump(processed, f)
    print("Saved processed data to", args.output)

if __name__ == "__main__":
    main()