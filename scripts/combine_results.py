import pandas as pd

def combine_results(rule_based_csv_path, ml_csv_path, output_csv_path):
    rule_based = pd.read_csv(rule_based_csv_path)
    ml_results = pd.read_csv(ml_csv_path)

    # Combine and deduplicate
    combined_results = pd.concat([rule_based, ml_results]).drop_duplicates()
    combined_results.to_csv(output_csv_path, index=False)

# --- main.py ---
from scripts.rule_based_detection import rule_based_detection
from scripts.ml_detection import ml_detection
from scripts.combine_results import combine_results

if __name__ == "__main__":
    # File paths
    input_csv = "data/input.csv"
    rule_based_csv = "data/rule_based_results.csv"
    ml_csv = "data/ml_results.csv"
    combined_csv = "data/combined_results.csv"

    # Execute steps
    print("Running rule-based detection...")
    rule_based_detection(input_csv, rule_based_csv)

    print("Running machine learning detection...")
    ml_detection(input_csv, ml_csv)

    print("Combining results...")
    combine_results(rule_based_csv, ml_csv, combined_csv)

    print("Detection completed. Results saved.")
