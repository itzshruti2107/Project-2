from utils import load_data, show_data, plot_data
from model import train_model, predict_marks
from sklearn.metrics import r2_score

# Load data
data = load_data()

print("\n===== Student Performance Prediction System =====")

# Missing Values Check
print("\nChecking Missing Values...")
print(data.isnull().sum())

# Show Data
show_data(data)

# Feature Selection
X = data[["Attendance", "StudyHours", "Assignments"]]
y = data["FinalMarks"]

# Train Model
model = train_model(data)

# Accuracy
predictions = model.predict(X)
accuracy = r2_score(y, predictions)

print(f"\nModel Accuracy (R² Score): {accuracy:.2f}")

# Data Visualization
plot_data(data)

# Prediction
predict_marks(model)

print("\nProject Completed Successfully!")