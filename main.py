import tkinter as tk
from tkinter import messagebox

# --- Function to Calculate Interest ---
def calculate_interest():
    try:
        principal = float(entry_principal.get())
        rate = float(entry_rate.get())
        time = float(entry_time.get())

        # Simple Interest Formula
        interest = (principal * rate * time) / 100
        total = principal + interest

        label_result.config(
            text=f"Interest: {interest:.2f}\nTotal Amount: {total:.2f}"
        )
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers.")

# --- Window Setup ---
root = tk.Tk()
root.title("Interest Calculator")
root.geometry("400x350")
root.config(bg="#eef3f7")

title = tk.Label(root, text="Interest Calculator", font=("Arial", 18, "bold"), bg="#eef3f7")
title.pack(pady=10)

# --- Input Frame ---
frame = tk.Frame(root, bg="#eef3f7")
frame.pack(pady=10)

# Principal
tk.Label(frame, text="Principal Amount:", font=("Arial", 12), bg="#eef3f7").grid(row=0, column=0, sticky="w")
entry_principal = tk.Entry(frame, font=("Arial", 12))
entry_principal.grid(row=0, column=1, pady=5, padx=10)

# Rate
tk.Label(frame, text="Interest Rate (%):", font=("Arial", 12), bg="#eef3f7").grid(row=1, column=0, sticky="w")
entry_rate = tk.Entry(frame, font=("Arial", 12))
entry_rate.grid(row=1, column=1, pady=5, padx=10)

# Time
tk.Label(frame, text="Time (years):", font=("Arial", 12), bg="#eef3f7").grid(row=2, column=0, sticky="w")
entry_time = tk.Entry(frame, font=("Arial", 12))
entry_time.grid(row=2, column=1, pady=5, padx=10)

# --- Button ---
btn_calc = tk.Button(root, text="Calculate", font=("Arial", 14), bg="#4a90e2", fg="white", width=12,
                     command=calculate_interest)
btn_calc.pack(pady=15)

# --- Result ---
label_result = tk.Label(root, text="Interest: \nTotal Amount: ", font=("Arial", 14), bg="#eef3f7")
label_result.pack(pady=10)

root.mainloop()
