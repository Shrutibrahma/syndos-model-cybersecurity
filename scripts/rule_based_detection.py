import pandas as pd

# Path to the input file
input_csv_path = "C:\\Users\\shrut\\Desktop\\Cybersecurity AI Project\\Project_SynDos_Model_1\\data\\Jan09-Cleaned-hping-port80.csv"
updated_csv_path = "C:\\Users\\shrut\\Desktop\\Cybersecurity AI Project\\Project_SynDos_Model_1\\data\\updated_dataset.csv"
rule_based_output_path = "C:\\Users\\shrut\\Desktop\\Cybersecurity AI Project\\Project_SynDos_Model_1\\data\\rule_based_results.csv"

# Function to add derived features
def add_derived_features(data):
    # Add calculated features
    data['SYN Without ACK'] = data['tcp.syn_no_ack']  # Assuming this is a binary column
    data['SYN_Rate'] = data.groupby('ip.src')['SYN Without ACK'].transform('sum')
    data['Total_Packets'] = data.groupby('ip.src')['SYN Without ACK'].transform('count')
    data['SYN_Percentage'] = (data['SYN_Rate'] / data['Total_Packets']) * 100
    return data

# Function for rule-based detection
def rule_based_detection(input_csv_path, output_csv_path):
    data = pd.read_csv(input_csv_path)
    
    # Add derived features
    data = add_derived_features(data)

    # Define thresholds
    threshold_syn_rate = 100
    rule_based_detected = data[
        (data['SYN Without ACK'] == 1) & 
        (data['SYN_Rate'] > threshold_syn_rate)
    ]

    # Save results
    rule_based_detected['Detection Method'] = 'Rule-Based'
    rule_based_detected[['ip.src', 'ip.dst', 'Detection Method']].to_csv(output_csv_path, index=False)

# Main script logic
if __name__ == "__main__":
    # Load data
    data = pd.read_csv(input_csv_path)

    # Add derived features and save updated dataset
    data = add_derived_features(data)
    print("Column names after adding derived features:")
    print(data.columns.tolist())
    data.to_csv(updated_csv_path, index=False)

    # Run rule-based detection
    print("Running rule-based detection...")
    rule_based_detection(updated_csv_path, rule_based_output_path)
    print(f"Rule-based results saved to: {rule_based_output_path}")
