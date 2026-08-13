import pandas as pd

# File paths
input_csv_path = "C:\Users\shrut\Desktop\trial csv .csv"
output_csv_path = "C:\Users\shrut\Desktop\outputtrial.csv"

# Load the data
data = pd.read_csv(input_csv_path)

# Filter relevant data (TCP packets with SYN flag)
tcp_data = data[data['_ws.col.Protocol'] == 'TCP']

# Add derived features
tcp_data['SYN Without ACK'] = tcp_data['tcp.syn_no_ack']
tcp_data['SYN_Rate'] = tcp_data.groupby('ip.src')['SYN Without ACK'].transform('sum')
tcp_data['Total_Packets'] = tcp_data.groupby('ip.src')['SYN Without ACK'].transform('count')
tcp_data['SYN_Percentage'] = (tcp_data['SYN_Rate'] / tcp_data['Total_Packets']) * 100

# Define threshold for potential SYN flood
threshold_syn_rate = 100

# Rule-based detection
rule_based_detected = tcp_data[
    (tcp_data['SYN Without ACK'] == 1) &
    (tcp_data['SYN_Rate'] > threshold_syn_rate)
]

# Select relevant columns for output
output_columns = ['ip.src', 'ip.dst', 'SYN_Rate', 'Total_Packets', 'SYN_Percentage']
rule_based_results = rule_based_detected[output_columns].drop_duplicates()

# Save results to a CSV file
rule_based_results.to_csv(output_csv_path, index=False)

print(f"Analysis complete. Results saved to: {output_csv_path}")
