import tkinter as tk
from tkinter import ttk, messagebox, colorchooser
from datetime import datetime, timedelta, date
import calendar
from tasks import Task, TaskManager, TASK_TYPES, PRIORITY_LEVELS, PREDEFINED_COLORS
from taskmeds import taskmeds

class GridLayoutApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Grid Layout Example")
        self.root.geometry("1200x700")

        # Initialize task management
        self.task_manager = TaskManager()

        # Initialize week tracking
        self.current_week_start = self.get_week_start(datetime.now())
        
        # Track current view state
        self.current_view = "daily"  # "daily" or "loose_list"
        
        # Track current task being edited
        self.current_editing_task = None

        # Configure grid weights for resizing
        # Columns: left bar (fixed), center (weight 5), right bar (weight 1)
        self.root.columnconfigure(0, weight=0, minsize=260)  # Left bar - fixed to calendar width
        self.root.columnconfigure(1, weight=5)  # Center - main area
        self.root.columnconfigure(2, weight=1)  # Right bar - thinner

        # Rows: top bars (weight 1), main content (weight 8)
        self.root.rowconfigure(0, weight=1)     # Top bar 1
        self.root.rowconfigure(1, weight=1)     # Top bar 2  
        self.root.rowconfigure(2, weight=8)     # Main content area

        self.create_layout()
    
    def create_layout(self):
        # Left sidebar (thicker) - spans all rows
        left_frame = tk.Frame(self.root, bg="lightblue", relief="raised", bd=2)
        left_frame.grid(row=0, column=0, rowspan=3, sticky="ns", padx=0, pady=2)

        # Add month calendar to left sidebar
        self.create_month_calendar(left_frame)

        # Menu items below calendar (use grid instead of pack)
        menu_label = tk.Label(left_frame, text="MENU", bg="lightblue", font=("Arial", 10, "bold"))
        menu_label.grid(row=2, column=0, pady=(20,5), sticky="ew")

        # View switching buttons
        self.daily_btn = tk.Button(left_frame, text="Daily Taskview", command=self.switch_to_daily)
        self.daily_btn.grid(row=3, column=0, pady=2, padx=10, sticky="ew")

        self.loose_list_btn = tk.Button(left_frame, text="Loose List Taskview", command=self.switch_to_loose_list)
        self.loose_list_btn.grid(row=4, column=0, pady=2, padx=10, sticky="ew")
        
        # Highlight the active button initially
        self.update_button_states()
        
        # Top bar 1 (above center)
        top_bar1 = tk.Frame(self.root, bg="lightgreen", relief="raised", bd=2)
        top_bar1.grid(row=0, column=1, sticky="ew", padx=2, pady=2)
        
        tk.Label(top_bar1, text="TOP BAR 1 - Toolbar", bg="lightgreen", 
                font=("Arial", 10, "bold")).pack(side="left", padx=10)
        tk.Button(top_bar1, text="File").pack(side="left", padx=2)
        tk.Button(top_bar1, text="Edit").pack(side="left", padx=2)
        tk.Button(top_bar1, text="View").pack(side="left", padx=2)
        
        # Top bar 2 (week switcher)
        self.top_bar2 = tk.Frame(self.root, bg="lightyellow", relief="raised", bd=2)
        self.top_bar2.grid(row=1, column=1, sticky="ew", padx=2, pady=2)
        
        self.create_week_switcher(self.top_bar2)
        
        # Center main content area
        self.center_frame = tk.Frame(self.root, bg="white", relief="sunken", bd=2)
        self.center_frame.grid(row=2, column=1, sticky="nsew", padx=2, pady=2)
        
        # Initialize with daily view
        self.create_current_view()
        
        # Right sidebar (thinner) - spans all rows  
        self.right_frame = tk.Frame(self.root, bg="lightcoral", relief="raised", bd=2)
        self.right_frame.grid(row=0, column=2, rowspan=3, sticky="nsew", padx=2, pady=2)
        
        # Configure right frame grid
        self.right_frame.columnconfigure(0, weight=1)
        
        self.create_right_sidebar()
    
    def switch_to_daily(self):
        """Switch to Daily Taskview"""
        if self.current_view != "daily":
            self.current_view = "daily"
            self.update_button_states()
            self.show_week_switcher()
            self.create_current_view()
    
    def switch_to_loose_list(self):
        """Switch to Loose List Taskview"""
        if self.current_view != "loose_list":
            self.current_view = "loose_list"
            self.update_button_states()
            self.hide_week_switcher()
            self.create_current_view()
    
    def update_button_states(self):
        """Update button appearance based on current view"""
        if self.current_view == "daily":
            self.daily_btn.config(relief="sunken", bg="lightgray")
            self.loose_list_btn.config(relief="raised", bg="SystemButtonFace")
        else:
            self.daily_btn.config(relief="raised", bg="SystemButtonFace")
            self.loose_list_btn.config(relief="sunken", bg="lightgray")
    
    def show_week_switcher(self):
        """Show the week switcher bar"""
        self.top_bar2.grid()
    
    def hide_week_switcher(self):
        """Hide the week switcher bar"""
        self.top_bar2.grid_remove()
    
    def create_current_view(self):
        """Create the appropriate view based on current_view state"""
        # Clear the center frame
        for widget in self.center_frame.winfo_children():
            widget.destroy()
        
        if self.current_view == "daily":
            self.create_week_view()
        else:  # loose_list
            self.create_loose_list_view()
    
    def create_loose_list_view(self):
        """Create the loose list view showing all tasks"""
        title_label = tk.Label(self.center_frame, text="Loose List Taskview", 
                             bg="white", font=("Arial", 16, "bold"))
        title_label.pack(pady=(10, 20))
        
        # Create main content frame
        main_frame = tk.Frame(self.center_frame, bg="white")
        main_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Configure main_frame grid
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Filter/sort controls
        controls_frame = tk.Frame(main_frame, bg="lightgray", relief="raised", bd=2)
        controls_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        
        tk.Label(controls_frame, text="Filter by:", bg="lightgray", font=("Arial", 10, "bold")).pack(side="left", padx=5)
        
        # Filter options
        filter_frame = tk.Frame(controls_frame, bg="lightgray")
        filter_frame.pack(side="left", padx=10)
        
        tk.Label(filter_frame, text="Type:", bg="lightgray").grid(row=0, column=0, padx=2)
        self.type_filter = ttk.Combobox(filter_frame, values=["All"] + TASK_TYPES, width=10)
        self.type_filter.set("All")
        self.type_filter.grid(row=0, column=1, padx=2)
        self.type_filter.bind('<<ComboboxSelected>>', lambda e: self.refresh_loose_list())
        
        tk.Label(filter_frame, text="Priority:", bg="lightgray").grid(row=0, column=2, padx=2)
        self.priority_filter = ttk.Combobox(filter_frame, values=["All"] + PRIORITY_LEVELS, width=10)
        self.priority_filter.set("All")
        self.priority_filter.grid(row=0, column=3, padx=2)
        self.priority_filter.bind('<<ComboboxSelected>>', lambda e: self.refresh_loose_list())
        
        # Show completed checkbox
        self.show_completed = tk.BooleanVar(value=True)
        completed_check = tk.Checkbutton(controls_frame, text="Show Completed", 
                                       variable=self.show_completed, bg="lightgray",
                                       command=self.refresh_loose_list)
        completed_check.pack(side="right", padx=10)
        
        # Task list area
        list_frame = tk.Frame(main_frame, bg="white", relief="sunken", bd=2)
        list_frame.grid(row=1, column=0, sticky="nsew")
        
        # Configure scrollable task list
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Create canvas and scrollbar for task list
        self.task_list_canvas = tk.Canvas(list_frame, bg="white")
        task_scrollbar = tk.Scrollbar(list_frame, orient="vertical", command=self.task_list_canvas.yview)
        self.task_list_frame = tk.Frame(self.task_list_canvas, bg="white")
        
        self.task_list_frame.bind(
            "<Configure>",
            lambda e: self.task_list_canvas.configure(scrollregion=self.task_list_canvas.bbox("all"))
        )
        
        self.task_list_canvas.create_window((0, 0), window=self.task_list_frame, anchor="nw")
        self.task_list_canvas.configure(yscrollcommand=task_scrollbar.set)
        
        self.task_list_canvas.grid(row=0, column=0, sticky="nsew")
        task_scrollbar.grid(row=0, column=1, sticky="ns")
        
        # Populate task list
        self.refresh_loose_list()
    
    def refresh_loose_list(self):
        """Refresh the loose list view with filtered tasks"""
        if not hasattr(self, 'task_list_frame'):
            return
            
        # Clear existing task widgets
        for widget in self.task_list_frame.winfo_children():
            widget.destroy()
        
        # Get filtered tasks
        all_tasks = self.task_manager.get_all_tasks()
        filtered_tasks = []
        
        type_filter = getattr(self, 'type_filter', None)
        priority_filter = getattr(self, 'priority_filter', None)
        show_completed = getattr(self, 'show_completed', None)
        
        for task in all_tasks:
            # Apply filters
            if type_filter and type_filter.get() != "All" and task.task_type != type_filter.get():
                continue
            if priority_filter and priority_filter.get() != "All" and task.priority != priority_filter.get():
                continue
            if show_completed and not show_completed.get() and task.completed:
                continue
            
            filtered_tasks.append(task)
        
        # Sort tasks (incomplete first, then by priority, then by deadline)
        priority_order = {"Urgent": 0, "High": 1, "Medium": 2, "Low": 3}
        
        def sort_key(task):
            return (
                task.completed,  # False (incomplete) comes first
                priority_order.get(task.priority, 4),
                task.soft_deadline or datetime.max,
                task.name.lower()
            )
        
        filtered_tasks.sort(key=sort_key)
        
        if not filtered_tasks:
            no_tasks_label = tk.Label(self.task_list_frame, 
                                    text="No tasks found matching the current filters.",
                                    bg="white", font=("Arial", 12), fg="gray")
            no_tasks_label.pack(pady=50)
        else:
            for task in filtered_tasks:
                self.create_loose_list_task_widget(self.task_list_frame, task)
    
    def create_loose_list_task_widget(self, parent, task):
        """Create a task widget for the loose list view"""
        # Main task frame
        task_frame = tk.Frame(parent, bg="white", relief="groove", bd=2)
        task_frame.pack(fill="x", padx=5, pady=3)
        
        # Configure task frame grid
        task_frame.columnconfigure(1, weight=1)
        
        # Completion checkbox
        var = tk.BooleanVar(value=task.completed)
        checkbox = tk.Checkbutton(task_frame, variable=var, 
                                 command=lambda: self.toggle_task_completion(task, var.get()))
        checkbox.grid(row=0, column=0, rowspan=3, padx=5, pady=5, sticky="n")
        
        # Color indicator
        color_frame = tk.Frame(task_frame, bg=task.color, width=10, height=50)
        color_frame.grid(row=0, column=1, rowspan=3, sticky="ns", padx=(0,10))
        color_frame.grid_propagate(False)
        
        # Task name
        name_label = tk.Label(task_frame, text=task.name, font=("Arial", 12, "bold"),
                             anchor="w", bg="white")
        name_label.grid(row=0, column=2, sticky="ew", padx=5, pady=(5,2))
        
        # Task details (description, time, priority, type)
        details_text = []
        if task.description:
            desc_preview = task.description[:50] + "..." if len(task.description) > 50 else task.description
            details_text.append(f"Description: {desc_preview}")
        if task.approx_time:
            details_text.append(f"Time: {task.approx_time}")
        if task.task_type:
            details_text.append(f"Type: {task.task_type}")
        details_text.append(f"Priority: {task.priority}")
        
        details_label = tk.Label(task_frame, text=" | ".join(details_text), 
                               font=("Arial", 9), anchor="w", bg="white", fg="gray")
        details_label.grid(row=1, column=2, sticky="ew", padx=5)
        
        # Deadline and tags
        bottom_details = []
        if task.soft_deadline:
            deadline_str = task.soft_deadline.strftime("%Y-%m-%d")
            bottom_details.append(f"Deadline: {deadline_str}")
        if task.tags:
            tags_str = ", ".join(task.tags)
            if len(tags_str) > 30:
                tags_str = tags_str[:27] + "..."
            bottom_details.append(f"Tags: {tags_str}")
        
        if bottom_details:
            bottom_label = tk.Label(task_frame, text=" | ".join(bottom_details), 
                                   font=("Arial", 8), anchor="w", bg="white", fg="darkgray")
            bottom_label.grid(row=2, column=2, sticky="ew", padx=5, pady=(0,5))
        
        # Bind double-click to edit
        widgets_to_bind = [task_frame, name_label, details_label]
        if 'bottom_label' in locals():
            widgets_to_bind.append(bottom_label)
            
        for widget in widgets_to_bind:
            widget.bind("<Double-Button-1>", lambda e: self.edit_task(task))
        
        # Strike through text if completed
        if task.completed:
            name_label.config(fg="gray")
            details_label.config(fg="lightgray")
            if 'bottom_label' in locals():
                bottom_label.config(fg="lightgray")
    
    def get_week_start(self, date):
        """Get the Monday of the week containing the given date"""
        days_since_monday = date.weekday()
        monday = date - timedelta(days=days_since_monday)
        return monday.replace(hour=0, minute=0, second=0, microsecond=0)
    
    def create_right_sidebar(self):
        """Create the right sidebar with task controls"""
        # Clear existing content
        for widget in self.right_frame.winfo_children():
            widget.destroy()
        
        # Title
        title_label = tk.Label(self.right_frame, text="TASK\nMANAGER", 
                              bg="lightcoral", font=("Arial", 10, "bold"))
        title_label.grid(row=0, column=0, pady=10, sticky="ew")
        
        # Add Task button
        add_btn = tk.Button(self.right_frame, text="Add Task", width=12,
                           command=self.open_add_task_dialog)
        add_btn.grid(row=1, column=0, pady=5, padx=5, sticky="ew")
        
        # Other buttons
        buttons = ["Refresh View", "Export Tasks", "Settings"]
        for i, btn_text in enumerate(buttons, start=2):
            btn = tk.Button(self.right_frame, text=btn_text, width=12)
            btn.grid(row=i, column=0, pady=5, padx=5, sticky="ew")
        
        # Task dialog area (initially hidden)
        self.task_dialog_frame = tk.Frame(self.right_frame, bg="white", relief="sunken", bd=2)
        
        # Spacer to push everything to top
        spacer = tk.Frame(self.right_frame, bg="lightcoral")
        spacer.grid(row=10, column=0, sticky="nsew")
        self.right_frame.rowconfigure(10, weight=1)
    
    def open_add_task_dialog(self):
        """Open the add task dialog in the right sidebar"""
        self.current_editing_task = None
        self.show_task_dialog()
    
    def show_task_dialog(self, selected_date=None):
        """Show the task creation/editing dialog"""
        self.task_dialog_frame.grid(row=5, column=0, columnspan=1, sticky="ew", padx=5, pady=10)
        
        # Clear existing dialog content
        for widget in self.task_dialog_frame.winfo_children():
            widget.destroy()
        
        # Dialog title
        title_text = "Edit Task" if self.current_editing_task else "Add New Task"
        dialog_title = tk.Label(self.task_dialog_frame, text=title_text, 
                               bg="white", font=("Arial", 12, "bold"))
        dialog_title.grid(row=0, column=0, columnspan=2, pady=5, sticky="ew")
        
        # Task fields
        fields = {}
        row = 1
        
        # Name field
        tk.Label(self.task_dialog_frame, text="Name:", bg="white").grid(row=row, column=0, sticky="w", padx=5)
        fields['name'] = tk.Entry(self.task_dialog_frame, width=15)
        fields['name'].grid(row=row, column=1, padx=5, pady=2, sticky="ew")
        row += 1
        
        # Description field
        tk.Label(self.task_dialog_frame, text="Description:", bg="white").grid(row=row, column=0, sticky="nw", padx=5)
        fields['description'] = tk.Text(self.task_dialog_frame, width=15, height=3)
        fields['description'].grid(row=row, column=1, padx=5, pady=2, sticky="ew")
        row += 1
        
        # Approx time field
        tk.Label(self.task_dialog_frame, text="Time needed:", bg="white").grid(row=row, column=0, sticky="w", padx=5)
        fields['approx_time'] = tk.Entry(self.task_dialog_frame, width=15)
        fields['approx_time'].grid(row=row, column=1, padx=5, pady=2, sticky="ew")
        row += 1
        
        # Soft deadline
        tk.Label(self.task_dialog_frame, text="Deadline:", bg="white").grid(row=row, column=0, sticky="w", padx=5)
        deadline_frame = tk.Frame(self.task_dialog_frame, bg="white")
        deadline_frame.grid(row=row, column=1, padx=5, pady=2, sticky="ew")
        
        fields['deadline_date'] = tk.Entry(deadline_frame, width=10)
        fields['deadline_date'].pack(side="left")
        tk.Label(deadline_frame, text=" (YYYY-MM-DD)", bg="white", font=("Arial", 7)).pack(side="left")
        row += 1
        
        # Task type
        tk.Label(self.task_dialog_frame, text="Type:", bg="white").grid(row=row, column=0, sticky="w", padx=5)
        fields['task_type'] = ttk.Combobox(self.task_dialog_frame, values=TASK_TYPES, width=12)
        fields['task_type'].grid(row=row, column=1, padx=5, pady=2, sticky="ew")
        fields['task_type'].set("General")
        row += 1
        
        # Priority
        tk.Label(self.task_dialog_frame, text="Priority:", bg="white").grid(row=row, column=0, sticky="w", padx=5)
        fields['priority'] = ttk.Combobox(self.task_dialog_frame, values=PRIORITY_LEVELS, width=12)
        fields['priority'].grid(row=row, column=1, padx=5, pady=2, sticky="ew")
        fields['priority'].set("Medium")
        row += 1
        
        # Color
        tk.Label(self.task_dialog_frame, text="Color:", bg="white").grid(row=row, column=0, sticky="w", padx=5)
        color_frame = tk.Frame(self.task_dialog_frame, bg="white")
        color_frame.grid(row=row, column=1, padx=5, pady=2, sticky="ew")
        
        fields['color_var'] = tk.StringVar(value="#ADD8E6")
        fields['color_preview'] = tk.Frame(color_frame, width=20, height=20, bg="#ADD8E6", relief="solid", bd=1)
        fields['color_preview'].pack(side="left", padx=(0,5))
        tk.Button(color_frame, text="Pick", command=lambda: self.pick_color(fields)).pack(side="left")
        row += 1
        
        # Tags
        tk.Label(self.task_dialog_frame, text="Tags:", bg="white").grid(row=row, column=0, sticky="w", padx=5)
        fields['tags'] = tk.Entry(self.task_dialog_frame, width=15)
        fields['tags'].grid(row=row, column=1, padx=5, pady=2, sticky="ew")
        tk.Label(self.task_dialog_frame, text="(comma separated)", bg="white", font=("Arial", 7)).grid(row=row+1, column=1, sticky="w", padx=5)
        row += 2
        
        # Buttons
        button_frame = tk.Frame(self.task_dialog_frame, bg="white")
        button_frame.grid(row=row, column=0, columnspan=2, pady=10, sticky="ew")
        
        save_text = "Update" if self.current_editing_task else "Save"
        tk.Button(button_frame, text=save_text, bg="lightgreen",
                 command=lambda: self.save_task(fields, selected_date)).pack(side="left", padx=5)
        tk.Button(button_frame, text="Cancel", bg="lightgray",
                 command=self.hide_task_dialog).pack(side="left", padx=5)
        
        if self.current_editing_task:
            tk.Button(button_frame, text="Delete", bg="lightcoral",
                     command=self.delete_current_task).pack(side="left", padx=5)
        
        # Configure column weight
        self.task_dialog_frame.columnconfigure(1, weight=1)
        
        # Pre-fill fields if editing
        if self.current_editing_task:
            self.populate_task_fields(fields)
        elif selected_date:
            fields['deadline_date'].insert(0, selected_date.strftime("%Y-%m-%d"))
    
    def pick_color(self, fields):
        """Open color picker dialog"""
        color = colorchooser.askcolor(title="Choose task color")
        if color[1]:  # color[1] is the hex value
            fields['color_var'].set(color[1])
            fields['color_preview'].config(bg=color[1])
    
    def populate_task_fields(self, fields):
        """Populate dialog fields when editing a task"""
        task = self.current_editing_task
        fields['name'].insert(0, task.name)
        fields['description'].insert('1.0', task.description)
        fields['approx_time'].insert(0, task.approx_time)
        if task.soft_deadline:
            fields['deadline_date'].insert(0, task.soft_deadline.strftime("%Y-%m-%d"))
        fields['task_type'].set(task.task_type)
        fields['priority'].set(task.priority)
        fields['color_var'].set(task.color)
        fields['color_preview'].config(bg=task.color)
        fields['tags'].insert(0, ", ".join(task.tags))
    
    def save_task(self, fields, selected_date=None):
        """Save the task (create new or update existing)"""
        try:
            # Get form data
            name = fields['name'].get().strip()
            if not name:
                messagebox.showerror("Error", "Task name is required!")
                return
            
            description = fields['description'].get('1.0', tk.END).strip()
            approx_time = fields['approx_time'].get().strip()
            task_type = fields['task_type'].get()
            priority = fields['priority'].get()
            color = fields['color_var'].get()
            tags_text = fields['tags'].get().strip()
            tags = [tag.strip() for tag in tags_text.split(",") if tag.strip()]
            
            # Parse deadline
            deadline_str = fields['deadline_date'].get().strip()
            soft_deadline = None
            if deadline_str:
                try:
                    deadline_date = datetime.strptime(deadline_str, "%Y-%m-%d")
                    soft_deadline = deadline_date
                except ValueError:
                    messagebox.showerror("Error", "Invalid date format! Use YYYY-MM-DD")
                    return
            
            if self.current_editing_task:
                # Update existing task
                self.task_manager.update_task(
                    self.current_editing_task.id,
                    name=name, description=description, approx_time=approx_time,
                    soft_deadline=soft_deadline, color=color, task_type=task_type,
                    tags=tags, priority=priority
                )
                messagebox.showinfo("Success", "Task updated successfully!")
            else:
                # Create new task
                task = Task(
                    name=name, description=description, approx_time=approx_time,
                    soft_deadline=soft_deadline, color=color, task_type=task_type,
                    tags=tags, priority=priority
                )
                self.task_manager.add_task(task)
                messagebox.showinfo("Success", "Task created successfully!")
            
            self.hide_task_dialog()
            self.refresh_current_view()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save task: {str(e)}")
    
    def delete_current_task(self):
        """Delete the currently editing task"""
        if self.current_editing_task:
            if messagebox.askyesno("Confirm Delete", 
                                 f"Are you sure you want to delete '{self.current_editing_task.name}'?"):
                self.task_manager.delete_task(self.current_editing_task.id)
                messagebox.showinfo("Success", "Task deleted successfully!")
                self.hide_task_dialog()
                self.refresh_current_view()
    
    def hide_task_dialog(self):
        """Hide the task dialog"""
        self.task_dialog_frame.grid_remove()
        self.current_editing_task = None
    
    def refresh_current_view(self):
        """Refresh the current view to show updated tasks"""
        if self.current_view == "daily":
            self.update_week_view()
        else:
            self.create_current_view()  # Refresh loose list view
        """Get the Monday of the week containing the given date"""
        days_since_monday = date.weekday()
        monday = date - timedelta(days=days_since_monday)
        return monday.replace(hour=0, minute=0, second=0, microsecond=0)
    
    def create_week_switcher(self, parent):
        """Create the week switcher bar"""
        # Left arrow button
        left_btn = tk.Button(parent, text="◀", font=("Arial", 14), 
                           command=self.previous_week, width=3)
        left_btn.pack(side="left", padx=10, pady=5)
        
        # Week display label
        self.week_label_var = tk.StringVar()
        self.update_week_label()
        week_label = tk.Label(parent, textvariable=self.week_label_var, 
                            bg="lightyellow", font=("Arial", 12, "bold"))
        week_label.pack(side="left", expand=True)
        
        # Right arrow button  
        right_btn = tk.Button(parent, text="▶", font=("Arial", 14), 
                            command=self.next_week, width=3)
        right_btn.pack(side="right", padx=10, pady=5)
        
        # Today button (to quickly go back to current week)
        today_btn = tk.Button(parent, text="Today", command=self.go_to_today)
        today_btn.pack(side="right", padx=5, pady=5)
    
    def update_week_label(self):
        """Update the week display label"""
        week_end = self.current_week_start + timedelta(days=6)
        start_str = self.current_week_start.strftime("%b %d, %Y")
        end_str = week_end.strftime("%b %d, %Y")
        self.week_label_var.set(f"{start_str} - {end_str}")
    
    def previous_week(self):
        """Go to previous week"""
        self.current_week_start -= timedelta(days=7)
        self.update_week_label()
        self.update_month_year_label()
        self.update_calendar()
        self.update_week_view()
    
    def next_week(self):
        """Go to next week"""
        self.current_week_start += timedelta(days=7)
        self.update_week_label()
        self.update_month_year_label()
        self.update_calendar()
        self.update_week_view()
    
    def go_to_today(self):
        """Go back to current week"""
        self.current_week_start = self.get_week_start(datetime.now())
        self.update_week_label()
        self.update_month_year_label()
        self.update_calendar()
        self.update_week_view()
    
    def create_week_view(self):
        """Create the 7-day week view"""
        # Title
        title_label = tk.Label(self.center_frame, text="Week View", 
                             bg="white", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Create frame for day columns
        self.days_frame = tk.Frame(self.center_frame, bg="white")
        self.days_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Configure columns and row for equal spacing
        for i in range(7):
            self.days_frame.columnconfigure(i, weight=1)
        self.days_frame.rowconfigure(0, weight=1)

        self.day_frames = []
        self.update_week_view()
    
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

            # Sample content
            tk.Label(content_frame, text="Tasks for this day\nwould go here", bg="white", font=("Arial", 8)).pack(pady=10)

            self.day_frames.append(day_frame)
    
    def create_month_calendar(self, parent):
        """Create a mini month calendar in the sidebar"""
        # Month/Year label
        self.month_year_var = tk.StringVar()
        self.update_month_year_label()
        month_label = tk.Label(parent, textvariable=self.month_year_var, 
                        bg="lightblue", font=("Arial", 12, "bold"))
        month_label.grid(row=0, column=0, columnspan=1, pady=5, sticky="ew")

        # Calendar frame
        cal_frame = tk.Frame(parent, bg="white", relief="sunken", bd=2)
        cal_frame.grid(row=1, column=0, padx=10, pady=5, sticky="ew")

        # Days of week header
        days = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]
        header_frame = tk.Frame(cal_frame, bg="white")
        header_frame.grid(row=0, column=0, sticky="ew", pady=2)

        for i, day in enumerate(days):
                tk.Label(header_frame, text=day, bg="white", font=("Arial", 8, "bold"), 
                width=3).grid(row=0, column=i, padx=1)

        # Calendar grid frame
        self.cal_grid_frame = tk.Frame(cal_frame, bg="white")
        self.cal_grid_frame.grid(row=1, column=0, sticky="nsew", pady=2)

        # Make cal_frame expandable
        cal_frame.grid_rowconfigure(1, weight=1)
        cal_frame.grid_columnconfigure(0, weight=1)

        self.update_calendar()
    
    def update_month_year_label(self):
        """Update the month/year display"""
        current_month = self.current_week_start.strftime("%B %Y")
        self.month_year_var.set(current_month)
    
    def update_calendar(self):
        """Update the calendar grid with current month"""
        # Clear existing calendar
        for widget in self.cal_grid_frame.winfo_children():
            widget.destroy()
        
        # Get calendar data
        year = self.current_week_start.year
        month = self.current_week_start.month
        cal = calendar.monthcalendar(year, month)
        today = datetime.now().date()
        
        # Create calendar grid
        for week_num, week in enumerate(cal):
            for day_idx, day_num in enumerate(week):
                if day_num == 0:
                    # Empty day (previous/next month)
                    day_label = tk.Label(self.cal_grid_frame, text="", bg="white", width=3, height=1)
                else:
                    # Regular day
                    day_date = datetime(year, month, day_num).date()
                    bg_color = "white"
                    fg_color = "black"
                    # Highlight today
                    if day_date == today:
                        bg_color = "yellow"
                        fg_color = "black"
                    # Highlight days in current week (only in daily view)
                    if self.current_view == "daily":
                        week_start = self.current_week_start.date()
                        week_end = week_start + timedelta(days=6)
                        if week_start <= day_date <= week_end:
                            bg_color = "lightgreen"
                            fg_color = "black"
                    day_label = tk.Label(self.cal_grid_frame, text=str(day_num), 
                                       bg=bg_color, fg=fg_color, 
                                       font=("Arial", 8), width=3, height=1)
                    # Make days clickable to jump to that week (only in daily view)
                    if self.current_view == "daily":
                        day_label.bind("<Button-1>", 
                                     lambda e, date=day_date: self.jump_to_week(date))
                        day_label.bind("<Enter>", 
                                     lambda e: e.widget.config(bg="lightblue"))
                        day_label.bind("<Leave>", 
                                     lambda e, orig_bg=bg_color: e.widget.config(bg=orig_bg))
                day_label.grid(row=week_num, column=day_idx, padx=1, pady=1, sticky="nsew")
        # Make columns expand evenly
        for i in range(7):
            self.cal_grid_frame.grid_columnconfigure(i, weight=1)
    
    def jump_to_week(self, date):
        """Jump to the week containing the clicked date"""
        if self.current_view == "daily":
            self.current_week_start = self.get_week_start(datetime.combine(date, datetime.min.time()))
            self.update_week_label()
            self.update_month_year_label()
            self.update_calendar()
            self.update_week_view()

if __name__ == "__main__":
    root = tk.Tk()
    app = GridLayoutApp(root)
    root.mainloop()