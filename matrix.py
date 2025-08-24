import tkinter as tk
from tkinter import messagebox
import numpy as np

def parse_matrix(text):
    """Convert string input into numpy matrix"""
    try:
        rows = text.strip().split("\n")
        matrix = [list(map(float, row.split())) for row in rows if row.strip()]
        return np.array(matrix)
    except Exception:
        messagebox.showerror("Input Error", "Invalid matrix format! Use numbers separated by spaces, rows separated by new lines.")
        return None

def perform_operation():
    operation = operation_var.get()
    A_text = matrixA_entry.get("1.0", tk.END)
    B_text = matrixB_entry.get("1.0", tk.END)
    
    A = parse_matrix(A_text)
    B = parse_matrix(B_text) if B_text.strip() else None
    
    if A is None:
        return
    if operation in ["Addition", "Subtraction", "Multiplication"] and B is None:
        messagebox.showerror("Input Error", "Second matrix is required for this operation.")
        return
    
    try:
        if operation == "Addition":
            if A.shape == B.shape:
                result = A + B
            else:
                messagebox.showerror("Error", "Matrices must have the same dimensions for addition.")
                return
                
        elif operation == "Subtraction":
            if A.shape == B.shape:
                result = A - B
            else:
                messagebox.showerror("Error", "Matrices must have the same dimensions for subtraction.")
                return
                
        elif operation == "Multiplication":
            if A.shape[1] == B.shape[0]:
                result = A @ B
            else:
                messagebox.showerror("Error", "Columns of A must match rows of B for multiplication.")
                return
                
        elif operation == "Transpose (A)":
            result = A.T
            
        elif operation == "Determinant (A)":
            if A.shape[0] == A.shape[1]:
                det = np.linalg.det(A)
                result_box.delete("1.0", tk.END)
                result_box.insert(tk.END, f"Determinant: {det:.2f}")
                return
            else:
                messagebox.showerror("Error", "Determinant can only be calculated for square matrices.")
                return
                
        # Display result
        result_box.delete("1.0", tk.END)
        result_str = "\n".join([" ".join(f"{val:g}" for val in row) for row in result])
        result_box.insert(tk.END, result_str)

    
    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI setup
root = tk.Tk()
root.title("Matrix Operations Tool")
root.geometry("800x600")
root.config(bg="#f4f6f7")

# Labels
tk.Label(root, text="Matrix A", font=("Arial", 12, "bold"), bg="#f4f6f7").grid(row=0, column=0, padx=10, pady=5)
tk.Label(root, text="Matrix B", font=("Arial", 12, "bold"), bg="#f4f6f7").grid(row=0, column=1, padx=10, pady=5)

# Matrix inputs
matrixA_entry = tk.Text(root, height=10, width=35)
matrixA_entry.grid(row=1, column=0, padx=10, pady=5)

matrixB_entry = tk.Text(root, height=10, width=35)
matrixB_entry.grid(row=1, column=1, padx=10, pady=5)

# Dropdown for operations
operation_var = tk.StringVar(value="Addition")
operations = ["Addition", "Subtraction", "Multiplication", "Transpose (A)", "Determinant (A)"]

tk.Label(root, text="Choose Operation", font=("Arial", 12), bg="#f4f6f7").grid(row=2, column=0, padx=10, pady=10)
operation_menu = tk.OptionMenu(root, operation_var, *operations)
operation_menu.grid(row=2, column=1, padx=10, pady=10)

# Button
tk.Button(root, text="Compute", command=perform_operation, font=("Arial", 12, "bold"), bg="#3498db", fg="white").grid(row=3, column=0, columnspan=2, pady=15)

# Result box
tk.Label(root, text="Result", font=("Arial", 12, "bold"), bg="#f4f6f7").grid(row=4, column=0, padx=10, pady=5, columnspan=2)
result_box = tk.Text(root, height=10, width=75)
result_box.grid(row=5, column=0, columnspan=2, padx=10, pady=5)

root.mainloop()
