import tkinter as tk

root = tk.Tk()
root.title("Layout Examples")
root.geometry("")

# Create notebook-like sections using frames
pack_frame = tk.Frame(root, bg="lightblue", padx=10, pady=10)
grid_frame = tk.Frame(root, bg="lightgreen", padx=10, pady=10)
place_frame = tk.Frame(root, bg="lightyellow", padx=10, pady=10)

# 1. PACK - stacks widgets vertically or horizontally
tk.Label(pack_frame, text="PACK Layout", font=("Arial", 12, "bold"), bg="lightblue").pack()
tk.Label(pack_frame, text="Widgets stack vertically by default", bg="lightblue").pack(pady=2)
tk.Button(pack_frame, text="Button 1").pack(pady=2)
tk.Button(pack_frame, text="Button 2").pack(pady=2)

# Pack horizontally
h_frame = tk.Frame(pack_frame, bg="lightblue")
h_frame.pack(pady=5)
tk.Button(h_frame, text="Left").pack(side="left", padx=2)
tk.Button(h_frame, text="Right").pack(side="right", padx=2)

# 2. GRID - arranges in rows and columns (most flexible)
tk.Label(grid_frame, text="GRID Layout", font=("Arial", 12, "bold"), bg="lightgreen").grid(row=0, column=0, columnspan=2, pady=5)
tk.Label(grid_frame, text="Name:", bg="lightgreen").grid(row=1, column=0, sticky="e", padx=5)
tk.Entry(grid_frame, width=20).grid(row=1, column=1, padx=5, pady=2)
tk.Label(grid_frame, text="Email:", bg="lightgreen").grid(row=2, column=0, sticky="e", padx=5)
tk.Entry(grid_frame, width=20).grid(row=2, column=1, padx=5, pady=2)
tk.Button(grid_frame, text="Submit").grid(row=3, column=0, columnspan=2, pady=10)

# 3. PLACE - absolute positioning (rarely used)
tk.Label(place_frame, text="PLACE Layout", font=("Arial", 12, "bold"), bg="lightyellow").place(x=10, y=10)
tk.Button(place_frame, text="At (50,50)").place(x=50, y=50)
tk.Button(place_frame, text="At (150,80)").place(x=150, y=80)

# Arrange the main frames
pack_frame.pack(side="left", fill="both", expand=True)
grid_frame.pack(side="left", fill="both", expand=True)
place_frame.pack(side="left", fill="both", expand=True)

root.mainloop()