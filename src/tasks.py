import json
from datetime import datetime, date
from typing import List, Optional, Dict, Any
import os

class Task:
    def __init__(self, name: str, description: str = "", 
                 approx_time: str = "", soft_deadline: Optional[datetime] = None,
                 color: str = "#ADD8E6", task_type: str = "General", 
                 tags: List[str] = None, priority: str = "Medium",
                 completed: bool = False, task_id: Optional[int] = None):
        self.id = task_id
        self.name = name
        self.description = description
        self.approx_time = approx_time  # e.g., "30 mins", "2 hours"
        self.soft_deadline = soft_deadline
        self.color = color
        self.task_type = task_type  # e.g., "Work", "Personal", "Study"
        self.tags = tags or []
        self.priority = priority  # "Low", "Medium", "High"
        self.completed = completed
        self.created_date = datetime.now()
        self.modified_date = datetime.now()
    
    def mark_complete(self):
        self.completed = True
        self.modified_date = datetime.now()
    
    def mark_incomplete(self):
        self.completed = False
        self.modified_date = datetime.now()
    
    def update_task(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        self.modified_date = datetime.now()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert task to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'approx_time': self.approx_time,
            'soft_deadline': self.soft_deadline.isoformat() if self.soft_deadline else None,
            'color': self.color,
            'task_type': self.task_type,
            'tags': self.tags,
            'priority': self.priority,
            'completed': self.completed,
            'created_date': self.created_date.isoformat(),
            'modified_date': self.modified_date.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Task':
        """Create task from dictionary (JSON deserialization)"""
        task = cls(
            name=data['name'],
            description=data.get('description', ''),
            approx_time=data.get('approx_time', ''),
            color=data.get('color', '#ADD8E6'),
            task_type=data.get('task_type', 'General'),
            tags=data.get('tags', []),
            priority=data.get('priority', 'Medium'),
            completed=data.get('completed', False),
            task_id=data.get('id')
        )
        
        # Parse dates
        if data.get('soft_deadline'):
            task.soft_deadline = datetime.fromisoformat(data['soft_deadline'])
        if data.get('created_date'):
            task.created_date = datetime.fromisoformat(data['created_date'])
        if data.get('modified_date'):
            task.modified_date = datetime.fromisoformat(data['modified_date'])
        
        return task

class TaskManager:
    def __init__(self, data_file: str = "tasks.json"):
        self.tasks: List[Task] = []
        self.next_id = 1
        self.data_file = data_file
        self.load_tasks()
    
    def add_task(self, task: Task) -> int:
        """Add a new task and assign it an ID"""
        task.id = self.next_id
        self.tasks.append(task)
        self.next_id += 1
        self.save_tasks()
        return task.id
    
    def update_task(self, task_id: int, **kwargs) -> bool:
        """Update an existing task"""
        task = self.get_task_by_id(task_id)
        if task:
            task.update_task(**kwargs)
            self.save_tasks()
            return True
        return False
    
    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID"""
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            self.save_tasks()
            return True
        return False
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def get_tasks_for_date(self, target_date: date) -> List[Task]:
        """Get all tasks with soft deadline on a specific date"""
        return [task for task in self.tasks 
                if task.soft_deadline and task.soft_deadline.date() == target_date]
    
    def get_tasks_for_date_range(self, start_date: date, end_date: date) -> List[Task]:
        """Get all tasks within a date range"""
        return [task for task in self.tasks 
                if task.soft_deadline and start_date <= task.soft_deadline.date() <= end_date]
    
    def get_all_tasks(self) -> List[Task]:
        """Get all tasks"""
        return self.tasks.copy()
    
    def get_tasks_by_type(self, task_type: str) -> List[Task]:
        """Get tasks by type"""
        return [task for task in self.tasks if task.task_type == task_type]
    
    def get_tasks_by_priority(self, priority: str) -> List[Task]:
        """Get tasks by priority"""
        return [task for task in self.tasks if task.priority == priority]
    
    def get_tasks_by_tag(self, tag: str) -> List[Task]:
        """Get tasks containing a specific tag"""
        return [task for task in self.tasks if tag in task.tags]
    
    def get_incomplete_tasks(self) -> List[Task]:
        """Get all incomplete tasks"""
        return [task for task in self.tasks if not task.completed]
    
    def get_completed_tasks(self) -> List[Task]:
        """Get all completed tasks"""
        return [task for task in self.tasks if task.completed]
    
    def save_tasks(self):
        """Save all tasks to JSON file"""
        try:
            data = {
                'next_id': self.next_id,
                'tasks': [task.to_dict() for task in self.tasks]
            }
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving tasks: {e}")
    
    def load_tasks(self):
        """Load tasks from JSON file"""
        if not os.path.exists(self.data_file):
            return
        
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.next_id = data.get('next_id', 1)
            self.tasks = [Task.from_dict(task_data) for task_data in data.get('tasks', [])]
            
            # Ensure next_id is higher than any existing task ID
            if self.tasks:
                max_id = max(task.id for task in self.tasks if task.id)
                self.next_id = max(self.next_id, max_id + 1)
                
        except Exception as e:
            print(f"Error loading tasks: {e}")
            self.tasks = []
            self.next_id = 1

# Predefined options for dropdowns
TASK_TYPES = ["General", "Work", "Personal", "Study", "Health", "Shopping", "Social", "Creative"]
PRIORITY_LEVELS = ["Low", "Medium", "High", "Urgent"]
PREDEFINED_COLORS = {
    "Light Blue": "#ADD8E6",
    "Light Green": "#90EE90", 
    "Light Pink": "#FFB6C1",
    "Light Yellow": "#FFFFE0",
    "Light Orange": "#FFEAA7",
    "Light Purple": "#DDA0DD",
    "Light Gray": "#D3D3D3",
    "White": "#FFFFFF"
}