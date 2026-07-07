import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report, accuracy_score


data = pd.read_csv("data/sample_data.csv")

encoder_protocol = LabelEncoder()
encoder_service = LabelEncoder()
encoder_label = LabelEncoder()

data["protocol"] = encoder_protocol.fit_transform(data["protocol"])
data["service"] = encoder_service.fit_transform(data["service"])
data["label"] = encoder_label.fit_transform(data["label"])

X = data.drop("label", axis=1)
y = data["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
report = classification_report(y_test, predictions)

print("Model Accuracy:", accuracy)
print(report)

joblib.dump(model, "models/threat_model.pkl")
joblib.dump(encoder_protocol, "models/protocol_encoder.pkl")
joblib.dump(encoder_service, "models/service_encoder.pkl")
joblib.dump(encoder_label, "models/label_encoder.pkl")

with open("reports/model_report.txt", "w") as file:
    file.write(f"Model Accuracy: {accuracy}\n\n")
    file.write(report)

print("Model and report saved successfully.")

