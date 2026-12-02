import tkinter as tk
from tkinter import ttk, messagebox
import json
import os


# ==========================================
# APPLICATION SETTINGS
# ==========================================

FILE_NAME = "tasks.json"
BACKGROUND = "#f4f6f8"

PRIORITIES = ["High", "Medium", "Low"]
STATUSES = ["Pending", "Completed"]


# ==========================================
# TASK CLASS
# Handles and protects task information
# ==========================================

class Task:

    def __init__(self, task, staff, priority, status="Pending"):

        self.task = task
        self.staff = staff
        self.priority = priority
        self.status = status

    # --------------------------------------
    # TASK DESCRIPTION ENCAPSULATION
    # --------------------------------------

    @property
    def task(self):
        return self._task

    @task.setter
    def task(self, value):

        if isinstance(value, str) and value.strip():
            self._task = value.strip()

        else:
            raise ValueError(
                "Task description cannot be empty"
            )

    # --------------------------------------
    # STAFF NAME ENCAPSULATION
    # --------------------------------------

    @property
    def staff(self):
        return self._staff

    @staff.setter
    def staff(self, value):

        if isinstance(value, str) and value.strip():
            self._staff = value.strip()

        else:
            raise ValueError(
                "Staff name cannot be empty"
            )

    # --------------------------------------
    # PRIORITY ENCAPSULATION
    # --------------------------------------

    @property
    def priority(self):
        return self._priority

    @priority.setter
    def priority(self, value):

        if value in PRIORITIES:
            self._priority = value

        else:
            raise ValueError(
                "Priority must be High, Medium or Low"
            )

    # --------------------------------------
    # STATUS ENCAPSULATION
    # --------------------------------------

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):

        if value in STATUSES:
            self._status = value

        else:
            raise ValueError(
                "Status must be Pending or Completed"
            )

    # --------------------------------------
    # CONVERT OBJECT TO DICTIONARY
    # --------------------------------------

    def to_dict(self):

        return {
            "task": self.task,
            "staff": self.staff,
            "priority": self.priority,
            "status": self.status
        }


# ==========================================
# ACTIONHUB CLASS
# Manages the entire application
# ==========================================

class ActionHub:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("ActionHub Bank Branch Task Tracker")
        self.root.geometry("500x650")
        self.root.configure(bg=BACKGROUND)

        self.tasks = self.load_tasks()

        self.create_dashboard()
        self.update_dashboard()

    # ======================================
    # LOAD TASKS
    # ======================================

    def load_tasks(self):

        if not os.path.exists(FILE_NAME):
            return []

        try:

            with open(FILE_NAME, "r", encoding="utf-8") as file:
                saved_tasks = json.load(file)

            if not isinstance(saved_tasks, list):
                raise ValueError("Invalid task data format")

            task_objects = []

            for item in saved_tasks:

                if not isinstance(item, dict):
                    continue

                try:

                    task = Task(
                        item.get("task", ""),
                        item.get("staff", ""),
                        item.get("priority", "Medium"),
                        item.get("status", "Pending")
                    )

                    task_objects.append(task)

                except ValueError:
                    continue

            return task_objects

        except (json.JSONDecodeError, OSError, ValueError):

            messagebox.showerror(
                "File Error",
                "Unable to read tasks.json. "
                "The task list will start empty."
            )

            return []

    # ======================================
    # SAVE TASKS
    # ======================================

    def save_tasks(self):

        try:

            saved_tasks = [
                task.to_dict()
                for task in self.tasks
            ]

            with open(FILE_NAME, "w", encoding="utf-8") as file:

                json.dump(
                    saved_tasks,
                    file,
                    indent=4
                )

        except OSError:

            messagebox.showerror(
                "Error",
                "Unable to save tasks."
            )

    # ======================================
    # CREATE DASHBOARD
    # ======================================

    def create_dashboard(self):

        title_label = tk.Label(
            self.root,
            text="ACTIONHUB",
            bg=BACKGROUND,
            font=("Arial", 18, "bold")
        )

        title_label.pack(pady=20)

        dashboard_frame = tk.Frame(
            self.root,
            bg=BACKGROUND
        )

        dashboard_frame.pack(pady=20)

        self.total_label = tk.Label(
            dashboard_frame,
            text="Total Tasks: 0",
            bg=BACKGROUND,
            font=("Arial", 12, "bold")
        )

        self.total_label.pack(pady=5)

        self.pending_label = tk.Label(
            dashboard_frame,
            text="Pending Tasks: 0",
            bg=BACKGROUND,
            font=("Arial", 12, "bold")
        )

        self.pending_label.pack(pady=5)

        self.completed_label = tk.Label(
            dashboard_frame,
            text="Completed Tasks: 0",
            bg=BACKGROUND,
            font=("Arial", 12, "bold")
        )

        self.completed_label.pack(pady=5)

        self.high_priority_label = tk.Label(
            dashboard_frame,
            text="High Priority: 0",
            bg=BACKGROUND,
            font=("Arial", 12, "bold")
        )

        self.high_priority_label.pack(pady=5)

        button_frame = tk.Frame(
            self.root,
            bg=BACKGROUND
        )

        button_frame.pack(pady=25)

        buttons = [

            ("Add Task", self.add_task),
            ("View Tasks", self.view_tasks),
            ("Update Status", self.update_status),
            ("Delete Task", self.delete_task),
            ("Search Tasks", self.search_tasks),
            ("Exit", self.root.destroy)

        ]

        for label, action in buttons:

            tk.Button(
                button_frame,
                text=label,
                width=25,
                command=action
            ).pack(pady=5)

    # ======================================
    # UPDATE DASHBOARD COUNTERS
    # ======================================

    def update_dashboard(self):

        total = len(self.tasks)

        pending = sum(
            1 for task in self.tasks
            if task.status == "Pending"
        )

        completed = sum(
            1 for task in self.tasks
            if task.status == "Completed"
        )

        high_priority = sum(
            1 for task in self.tasks
            if task.priority == "High"
        )

        self.total_label.config(
            text=f"Total Tasks: {total}"
        )

        self.pending_label.config(
            text=f"Pending Tasks: {pending}"
        )

        self.completed_label.config(
            text=f"Completed Tasks: {completed}"
        )

        self.high_priority_label.config(
            text=f"High Priority: {high_priority}"
        )

    # ======================================
    # ADD TASK
    # ======================================

    def add_task(self):

        task_window = tk.Toplevel(self.root)

        task_window.title("Add Task")
        task_window.geometry("400x400")
        task_window.configure(bg=BACKGROUND)

        tk.Label(
            task_window,
            text="ADD NEW TASK",
            font=("Arial", 16, "bold"),
            bg=BACKGROUND
        ).pack(pady=15)

        tk.Label(
            task_window,
            text="Task:",
            bg=BACKGROUND
        ).pack()

        task_entry = tk.Entry(
            task_window,
            width=35
        )

        task_entry.pack(pady=5)

        tk.Label(
            task_window,
            text="Staff Name:",
            bg=BACKGROUND
        ).pack()

        staff_entry = tk.Entry(
            task_window,
            width=35
        )

        staff_entry.pack(pady=5)

        tk.Label(
            task_window,
            text="Priority:",
            bg=BACKGROUND
        ).pack()

        priority_combo = ttk.Combobox(
            task_window,
            values=PRIORITIES,
            state="readonly",
            width=32
        )

        priority_combo.pack(pady=5)
        priority_combo.set("Medium")

        def save_new_task():

            task_text = task_entry.get()
            staff_name = staff_entry.get()
            priority = priority_combo.get()

            try:

                new_task = Task(
                    task_text,
                    staff_name,
                    priority
                )

            except ValueError as error:

                messagebox.showwarning(
                    "Invalid Information",
                    str(error)
                )

                return

            self.tasks.append(new_task)

            self.save_tasks()
            self.update_dashboard()

            messagebox.showinfo(
                "Success",
                "Task added successfully."
            )

            task_window.destroy()

        tk.Button(
            task_window,
            text="Save Task",
            width=20,
            command=save_new_task
        ).pack(pady=20)

    # ======================================
    # CREATE TASK TABLE
    # ======================================

    def create_task_table(self, parent):

        columns = (
            "No.",
            "Task",
            "Staff",
            "Priority",
            "Status"
        )

        table = ttk.Treeview(
            parent,
            columns=columns,
            show="headings"
        )

        for column in columns:

            table.heading(
                column,
                text=column
            )

        table.column("No.", width=50)
        table.column("Task", width=300)
        table.column("Staff", width=150)
        table.column("Priority", width=100)
        table.column("Status", width=100)

        scrollbar = ttk.Scrollbar(
            parent,
            orient="vertical",
            command=table.yview
        )

        table.configure(
            yscrollcommand=scrollbar.set
        )

        table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        return table

    # ======================================
    # INSERT TASK ROW
    # ======================================

    def insert_task_row(self, table, index, task):

        table.insert(
            "",
            "end",
            values=(
                index,
                task.task,
                task.staff,
                task.priority,
                task.status
            )
        )

    # ======================================
    # VIEW TASKS
    # ======================================

    def view_tasks(self):

        view_window = tk.Toplevel(self.root)

        view_window.title("View Tasks")
        view_window.geometry("800x500")
        view_window.configure(bg=BACKGROUND)

        tk.Label(
            view_window,
            text="ACTIONHUB TASKS",
            font=("Arial", 18, "bold"),
            bg=BACKGROUND
        ).pack(pady=15)

        table_frame = tk.Frame(
            view_window,
            bg=BACKGROUND
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        table = self.create_task_table(table_frame)

        for index, task in enumerate(
            self.tasks,
            start=1
        ):

            self.insert_task_row(
                table,
                index,
                task
            )

    # ======================================
    # UPDATE TASK STATUS
    # ======================================

    def update_status(self):

        if not self.tasks:

            messagebox.showinfo(
                "No Tasks",
                "There are no tasks to update."
            )

            return

        status_window = tk.Toplevel(self.root)

        status_window.title("Update Status")
        status_window.geometry("400x300")
        status_window.configure(bg=BACKGROUND)

        tk.Label(
            status_window,
            text="UPDATE TASK STATUS",
            font=("Arial", 16, "bold"),
            bg=BACKGROUND
        ).pack(pady=15)

        tk.Label(
            status_window,
            text="Select Task:",
            bg=BACKGROUND
        ).pack()

        task_names = [

            f"{index}. {task.task}"

            for index, task in enumerate(
                self.tasks,
                start=1
            )

        ]

        task_combo = ttk.Combobox(
            status_window,
            values=task_names,
            state="readonly",
            width=35
        )

        task_combo.pack(pady=10)

        tk.Label(
            status_window,
            text="New Status:",
            bg=BACKGROUND
        ).pack()

        status_combo = ttk.Combobox(
            status_window,
            values=STATUSES,
            state="readonly",
            width=35
        )

        status_combo.pack(pady=10)
        status_combo.set("Completed")

        def save_status():

            selected = task_combo.current()

            if selected == -1:

                messagebox.showwarning(
                    "No Task",
                    "Please select a task."
                )

                return

            try:

                self.tasks[selected].status = (
                    status_combo.get()
                )

            except ValueError as error:

                messagebox.showwarning(
                    "Invalid Status",
                    str(error)
                )

                return

            self.save_tasks()
            self.update_dashboard()

            messagebox.showinfo(
                "Success",
                "Task status updated successfully."
            )

            status_window.destroy()

        tk.Button(
            status_window,
            text="Update Status",
            width=20,
            command=save_status
        ).pack(pady=20)

    # ======================================
    # DELETE TASK
    # ======================================

    def delete_task(self):

        if not self.tasks:

            messagebox.showinfo(
                "No Tasks",
                "There are no tasks to delete."
            )

            return

        delete_window = tk.Toplevel(self.root)

        delete_window.title("Delete Task")
        delete_window.geometry("400x300")
        delete_window.configure(bg=BACKGROUND)

        tk.Label(
            delete_window,
            text="DELETE TASK",
            font=("Arial", 16, "bold"),
            bg=BACKGROUND
        ).pack(pady=15)

        task_names = [

            f"{index}. {task.task}"

            for index, task in enumerate(
                self.tasks,
                start=1
            )

        ]

        task_combo = ttk.Combobox(
            delete_window,
            values=task_names,
            state="readonly",
            width=35
        )

        task_combo.pack(pady=20)

        def confirm_delete():

            selected = task_combo.current()

            if selected == -1:

                messagebox.showwarning(
                    "No Task",
                    "Please select a task."
                )

                return

            answer = messagebox.askyesno(
                "Confirm Delete",
                "Are you sure you want to delete this task?"
            )

            if answer:

                self.tasks.pop(selected)

                self.save_tasks()
                self.update_dashboard()

                messagebox.showinfo(
                    "Success",
                    "Task deleted successfully."
                )

                delete_window.destroy()

        tk.Button(
            delete_window,
            text="Delete Task",
            width=20,
            command=confirm_delete
        ).pack(pady=10)

    # ======================================
    # SEARCH TASKS
    # ======================================

    def search_tasks(self):

        search_window = tk.Toplevel(self.root)

        search_window.title("Search Tasks")
        search_window.geometry("800x500")
        search_window.configure(bg=BACKGROUND)

        tk.Label(
            search_window,
            text="SEARCH ACTIONHUB",
            font=("Arial", 18, "bold"),
            bg=BACKGROUND
        ).pack(pady=15)

        search_entry = tk.Entry(
            search_window,
            width=40
        )

        search_entry.pack(pady=10)

        table_frame = tk.Frame(
            search_window,
            bg=BACKGROUND
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        table = self.create_task_table(table_frame)

        def perform_search():

            for item in table.get_children():

                table.delete(item)

            search_text = (
                search_entry.get().strip().lower()
            )

            for index, task in enumerate(
                self.tasks,
                start=1
            ):

                if (

                    search_text in task.task.lower()

                    or search_text in task.staff.lower()

                    or search_text in task.priority.lower()

                    or search_text in task.status.lower()

                ):

                    self.insert_task_row(
                        table,
                        index,
                        task
                    )

        tk.Button(
            search_window,
            text="Search",
            width=20,
            command=perform_search
        ).pack(pady=10)

    # ======================================
    # RUN APPLICATION
    # ======================================

    def run(self):

        self.root.mainloop()


# ==========================================
# START ACTIONHUB
# ==========================================

if __name__ == "__main__":

    app = ActionHub()

    app.run()