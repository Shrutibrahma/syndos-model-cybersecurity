from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import pandas as pd

def ml_detection(input_csv_path, output_csv_path):
    # Load the dataset
    data = pd.read_csv(input_csv_path)

    # Check for required features and labels
    features = ['SYN Without ACK', 'SYN_Rate', 'Total_Packets', 'SYN_Percentage']
    label = 'Attack_Label'

    if not all(feature in data.columns for feature in features):
        raise ValueError(f"Missing one or more required features: {features}")
    if label not in data.columns:
        raise ValueError(f"Missing required label column: {label}")

    # Prepare features and labels
    X = data[features]
    y = data[label]

    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

    # Train a Random Forest model
    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)

    # Evaluate the model on the test set
    y_pred = model.predict(X_test)
    print("Classification Report:\n", classification_report(y_test, y_pred))
    print(f"Accuracy: {accuracy_score(y_test, y_pred):.2f}")

    # Predict on the entire dataset
    data['ML_Prediction'] = model.predict(X)
    ml_detected = data[data['ML_Prediction'] == 1]
    ml_detected['Detection Method'] = 'Machine Learning'

    # Save results
    ml_detected[['ip.src', 'ip.dst', 'Detection Method']].to_csv(output_csv_path, index=False)
    print(f"ML detection results saved to: {output_csv_path}")
