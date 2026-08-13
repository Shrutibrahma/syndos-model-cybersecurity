from scripts.rule_based_detection import rule_based_detection
from scripts.ml_detection import ml_detection
from scripts.combine_results import combine_results
import os

if __name__ == "__main__":
    # File paths
    input_csv = "C:\\Users\\shrut\\Desktop\\Cybersecurity AI Project\\Project_SynDos_Model_1\\data\\Jan09-Cleaned-hping-port80.csv"
    rule_based_csv = "C:\\Users\\shrut\\Desktop\\Cybersecurity AI Project\\Project_SynDos_Model_1\\data\\rule_based_results.csv"
    ml_csv = "C:\\Users\\shrut\\Desktop\\Cybersecurity AI Project\\Project_SynDos_Model_1\\data\\ml_results.csv"
    combined_csv = "C:\\Users\\shrut\\Desktop\\Cybersecurity AI Project\\Project_SynDos_Model_1\\data\\combined_results.csv"

    # Ensure input file exists
    if not os.path.exists(input_csv):
        print(f"Error: Input file not found at {input_csv}")
        exit(1)

    try:
        # Execute steps
        print("Running rule-based detection...")
        rule_based_detection(input_csv, rule_based_csv)
        print(f"Rule-based results saved to: {rule_based_csv}")

        print("Running machine learning detection...")
        ml_detection(input_csv, ml_csv)
        print(f"Machine learning results saved to: {ml_csv}")

        print("Combining results...")
        combine_results(rule_based_csv, ml_csv, combined_csv)
        print(f"Combined results saved to: {combined_csv}")

        print("Detection completed successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")
        exit(1)
