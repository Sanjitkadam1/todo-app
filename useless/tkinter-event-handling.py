import tkinter as tk

root = tk.Tk()
root.title("Event Handling")
root.geometry("400x300")

# Variables to store widget values
entry_var = tk.StringVar()
result_var = tk.StringVar()

# 1. Button command (most common)
def on_button_click():
    text = entry_var.get()
    result_var.set(f"You entered: {text}")

# 2. Key binding
def on_enter_key(event):
    on_button_click()  # Same action as button

# 3. Mouse events
def on_mouse_enter(event):
    event.widget.config(bg="lightblue")

def on_mouse_leave(event):
    event.widget.config(bg="white")

# Create widgets
tk.Label(root, text="Enter some text:").pack(pady=5)

entry = tk.Entry(root, textvariable=entry_var, width=30)
entry.pack(pady=5)
entry.bind("<Return>", on_enter_key)  # Bind Enter key
entry.bind("<Enter>", on_mouse_enter)  # Mouse hover
entry.bind("<Leave>", on_mouse_leave)  # Mouse leave

button = tk.Button(root, text="Process Text", command=on_button_click)
button.pack(pady=5)

result_label = tk.Label(root, textvariable=result_var, fg="blue")
result_label.pack(pady=5)

# Listbox with selection event
def on_listbox_select(event):
    selection = event.widget.curselection()
    if selection:
        item = event.widget.get(selection[0])
        result_var.set(f"Selected: {item}")

tk.Label(root, text="Select an item:").pack(pady=(20,5))
listbox = tk.Listbox(root, height=4)
items = ["Apple", "Banana", "Cherry", "Date"]
for item in items:
    listbox.insert(tk.END, item)
listbox.pack()
listbox.bind("<<ListboxSelect>>", on_listbox_select)

# Common key bindings
root.bind("<Control-q>", lambda e: root.quit())  # Ctrl+Q to quit

root.mainloop()