import tkinter as tk


def check_strength():
    password = entry.get()
    length = len(password)

    if length <= 5:
        strength_label.config(text="Weak", bg="red")
    elif 6 <= length <= 8:
        strength_label.config(text="Medium", bg="yellow")
    elif 9 <= length <= 12:
        strength_label.config(text="Strong", bg="lightgreen")
    else:
        strength_label.config(text="Very Strong", bg="darkgreen")


root = tk.Tk()
root.title("Password Strength Checker App")
root.geometry("400x400")


instruction_label = tk.Label(root, text="Enter your password below:", font=("Arial", 14))
instruction_label.pack(pady=20)


entry = tk.Entry(root, font=("Arial", 14), show="*")
entry.pack(pady=10)

check_button = tk.Button(root, text="Check Strength", font=("Arial", 12), command=check_strength)
check_button.pack(pady=20)

strength_label = tk.Label(root, text="Strength", font=("Arial", 16), width=20, height=2)
strength_label.pack(pady=20)

root.mainloop()
