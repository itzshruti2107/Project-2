import pandas as pd
import matplotlib.pyplot as plt

def load_data():
    return pd.read_csv("student_data.csv")

def show_data(data):
    print("\nStudent Data:\n")
    print(data)

def plot_data(data):
    plt.figure(figsize=(6,4))
    plt.scatter(data["StudyHours"], data["FinalMarks"])
    plt.title("Study Hours vs Final Marks")
    plt.xlabel("Study Hours")
    plt.ylabel("Final Marks")
    plt.grid(True)
    plt.savefig("charts/student_performance.png")
    plt.show()