import tkinter as tk
from tkinter import messagebox
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

def predict_fraud():
    try:
        values = []

        for entry in entries:
            val = float(entry.get())
            values.append(val)

        data = np.array(values).reshape(1, -1)

        prediction = model.predict(data)

        if prediction[0] == 1:
            result_label.config(
                text="⚠ FRAUD DETECTED",
                fg="red"
            )
        else:
            result_label.config(
                text="✅ SAFE TRANSACTION",
                fg="green"
            )

    except:
        messagebox.showerror(
            "Error",
            "Enter valid numeric values"
        )

# Main window
root = tk.Tk()
root.title("Credit Card Fraud Detection")
root.geometry("500x600")

# Create Canvas (for scrolling)
canvas = tk.Canvas(root)
scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)

scrollable_frame = tk.Frame(canvas)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Title
title = tk.Label(
    scrollable_frame,
    text="Credit Card Fraud Detection System",
    font=("Arial", 16, "bold")
)
title.pack(pady=10)

entries = []

# Create 30 input fields
for i in range(30):
    label = tk.Label(
        scrollable_frame,
        text=f"Feature {i+1}"
    )
    label.pack()

    entry = tk.Entry(scrollable_frame)
    entry.pack()

    entries.append(entry)

predict_btn = tk.Button(
    scrollable_frame,
    text="Predict Fraud",
    command=predict_fraud,
    bg="blue",
    fg="white"
)
predict_btn.pack(pady=10)

result_label = tk.Label(
    scrollable_frame,
    text="Result will appear here",
    font=("Arial", 12)
)
result_label.pack(pady=20)

root.mainloop()