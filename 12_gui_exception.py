# GUI & Exception Handling: 12.1 - 12.3
import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox

def open_and_show():
    fname = filedialog.askopenfilename(title="Select a text file")
    if not fname:
        return
    with open(fname, "r", encoding="utf-8", errors="ignore") as f:
        txt.delete("1.0", tk.END)
        txt.insert(tk.END, f.read())

def try_except_else_demo():
    try:
        x = int(input("Enter integer for try/except/else demo: "))
    except ValueError:
        print("Not an integer (except)")
    else:
        print("You entered integer:", x)

def try_finally_with_demo():
    f = None
    try:
        f = open("temp_demo.txt", "w")
        f.write("demo")
    finally:
        if f:
            f.close()
    # with/as demo
    with open("temp_demo.txt", "r") as f2:
        print("With/as read:", f2.read())

# Minimal GUI
root = tk.Tk()
root.title("File Viewer Demo")
btn = tk.Button(root, text="Open file", command=open_and_show)
btn.pack()
txt = scrolledtext.ScrolledText(root, width=80, height=20)
txt.pack()
if __name__ == "__main__":
    root.after(100, lambda: print("GUI ready; use buttons"))
    # run demos in console
    try_except_else_demo()
    try_finally_with_demo()
    root.mainloop()
