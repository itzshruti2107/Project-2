from sklearn.linear_model import LinearRegression

def train_model(data):
    X = data[["Attendance", "StudyHours", "Assignments"]]
    y = data["FinalMarks"]

    model = LinearRegression()
    model.fit(X, y)

    return model

def predict_marks(model):
    print("\nEnter Student Details:")
    attendance = float(input("Attendance (%): "))
    study_hours = float(input("Study Hours: "))
    assignments = float(input("Assignments Completed: "))

    prediction = model.predict([[attendance, study_hours, assignments]])

    print(f"\nPredicted Final Marks: {prediction[0]:.2f}")