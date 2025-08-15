import tkinter as tk
import json
from datetime import datetime, timedelta, date

class taskmeds:
    def update_week_view(self):
        """Update the week view with current week's days"""
        # Only update if we're in daily view and days_frame exists
        if self.current_view != "daily" or not hasattr(self, 'days_frame'):
            return
            
        # Clear existing day frames
        for frame in getattr(self, 'day_frames', []):
            if frame.winfo_exists():
                frame.destroy()
        self.day_frames = []
        
        # Create day columns
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        
        for i, day_name in enumerate(days):
            # Calculate the actual date for this day
            day_date = self.current_week_start + timedelta(days=i)

            # Create day frame with fixed width
            day_frame = tk.Frame(self.days_frame, bg="lightgray", relief="raised", bd=1, width=120)
            day_frame.grid(row=0, column=i, sticky="nsew", padx=2, pady=2)
            day_frame.grid_propagate(False)

            # Day header
            header_text = f"{day_name}\n{day_date.strftime('%m/%d')}"
            day_header = tk.Label(day_frame, text=header_text, bg="lightgray", font=("Arial", 10, "bold"))
            day_header.pack(pady=5)

            # Highlight today
            if day_date.date() == datetime.now().date():
                day_frame.config(bg="lightgreen")
                day_header.config(bg="lightgreen")

            # Content area for this day (where tasks would go)
            content_frame = tk.Frame(day_frame, bg="white", height=200)
            content_frame.pack(fill="both", expand=True, padx=5, pady=5)
            content_frame.pack_propagate(False)
            
            # Configure content frame for scrolling if needed
            content_frame.rowconfigure(0, weight=1)
            content_frame.columnconfigure(0, weight=1)
            
            # Create scrollable task list
            task_canvas = tk.Canvas(content_frame, bg="white", highlightthickness=0)
            scrollbar = tk.Scrollbar(content_frame, orient="vertical", command=task_canvas.yview)
            scrollable_frame = tk.Frame(task_canvas, bg="white")
            
            scrollable_frame.bind(
                "<Configure>",
                lambda e: task_canvas.configure(scrollregion=task_canvas.bbox("all"))
            )
            
            task_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            task_canvas.configure(yscrollcommand=scrollbar.set)
            
            task_canvas.grid(row=0, column=0, sticky="nsew")
            scrollbar.grid(row=0, column=1, sticky="ns")
            
            # Get tasks for this day
            day_tasks = self.task_manager.get_tasks_for_date(day_date.date())
            
            if day_tasks:
                for task in day_tasks:
                    self.create_task_widget(scrollable_frame, task)
            else:
                # Add placeholder text and double-click binding
                placeholder = tk.Label(scrollable_frame, text="Double-click\nto add task", 
                                     bg="white", font=("Arial", 8), fg="gray")
                placeholder.pack(pady=20)
            
            # Bind double-click to add task
            self.bind_double_click_to_frame(content_frame, day_date.date())
            self.bind_double_click_to_frame(scrollable_frame, day_date.date())

            self.day_frames.append(day_frame)
    
def create_task_widget(self, parent, task):
    """Create a widget to display a task"""
    task_frame = tk.Frame(parent, bg=task.color, relief="raised", bd=1)
    task_frame.pack(fill="x", padx=2, pady=2)
    
    # Task name (truncated if too long)
    name_text = task.name[:15] + "..." if len(task.name) > 15 else task.name
    name_label = tk.Label(task_frame, text=name_text, bg=task.color, 
                            font=("Arial", 8, "bold"))
    name_label.pack(anchor="w", padx=3, pady=1)
    
    # Time and priority info
    info_text = f"{task.approx_time} | {task.priority}"
    if len(info_text) > 20:
        info_text = info_text[:17] + "..."
    info_label = tk.Label(task_frame, text=info_text, bg=task.color, 
                            font=("Arial", 7))
    info_label.pack(anchor="w", padx=3)
    
    # Completion checkbox
    var = tk.BooleanVar(value=task.completed)
    checkbox = tk.Checkbutton(task_frame, variable=var, bg=task.color,
                                command=lambda: self.toggle_task_completion(task, var.get()))
    checkbox.pack(anchor="w", padx=3, pady=1)
    
    # Bind double-click to edit task
    task_frame.bind("<Double-Button-1>", lambda e: self.edit_task(task))
    name_label.bind("<Double-Button-1>", lambda e: self.edit_task(task))
    info_label.bind("<Double-Button-1>", lambda e: self.edit_task(task))

def bind_double_click_to_frame(self, frame, selected_date):
    """Bind double-click event to a frame for adding tasks"""
    frame.bind("<Double-Button-1>", lambda e: self.add_task_for_date(selected_date))
    
    # Also bind to all child widgets
    for child in frame.winfo_children():
        if isinstance(child, tk.Label) and child.cget("text") in ["Double-click\nto add task"]:
            child.bind("<Double-Button-1>", lambda e: self.add_task_for_date(selected_date))

def add_task_for_date(self, selected_date):
    """Add a task for a specific date"""
    self.current_editing_task = None
    self.show_task_dialog(selected_date)

def edit_task(self, task):
    """Edit an existing task"""
    self.current_editing_task = task
    self.show_task_dialog()

def toggle_task_completion(self, task, is_completed):
    """Toggle task completion status"""
    if is_completed:
        task.mark_complete()
    else:
        task.mark_incomplete()
    self.task_manager.save_tasks()
    self.refresh_current_view()