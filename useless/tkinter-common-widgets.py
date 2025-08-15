import tkinter as tk

root = tk.Tk()
root.title("Widget Examples")
root.geometry("400x500")

# Label - displays text
label = tk.Label(root, text="Hello, World!", font=("Arial", 14))
label.pack(pady=5)

# Entry - single line text input
entry = tk.Entry(root, width=30)
entry.pack(pady=5)

# Text - multi-line text input
text = tk.Text(root, height=5, width=40)
text.pack(pady=5)

# Button - clickable button
def button_clicked():
    print("Button was clicked!")
    
button = tk.Button(root, text="Click Me!", command=button_clicked)
button.pack(pady=5)

# Checkbutton - checkbox
check_var = tk.BooleanVar()
checkbox = tk.Checkbutton(root, text="Check me", variable=check_var)
checkbox.pack(pady=5)

# Radiobuttons - multiple choice (only one selected)
radio_var = tk.StringVar(value="option1")
radio1 = tk.Radiobutton(root, text="Option 1", variable=radio_var, value="option1")
radio2 = tk.Radiobutton(root, text="Option 2", variable=radio_var, value="option2")
radio1.pack()
radio2.pack()

# Listbox - list of items
listbox = tk.Listbox(root, height=4)
listbox.insert(0, "Item 1")
listbox.insert(1, "Item 2")
listbox.insert(2, "Item 3")
listbox.pack(pady=5)

# Frame - container for grouping widgets
frame = tk.Frame(root, bg="lightgray", padx=10, pady=10)
frame.pack(pady=5)

frame_label = tk.Label(frame, text="I'm in a frame!", bg="lightgray")
frame_label.pack()

root.mainloop()