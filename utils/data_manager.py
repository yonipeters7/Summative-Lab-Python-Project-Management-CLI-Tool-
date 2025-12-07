import json
import os
from models import User, Project, Task


class DataManager:
    def __init__(self, data_dir='data'):
        self.data_dir = data_dir
        self.users_file = os.path.join(data_dir, 'users.json')
        self.projects_file = os.path.join(data_dir, 'projects.json')
        self.tasks_file = os.path.join(data_dir, 'tasks.json')

        os.makedirs(data_dir, exist_ok=True)

        self.users = {}
        self.projects = {}
        self.tasks = {}

    def load_all_data(self):
        try:
            self.load_users()
            self.load_projects()
            self.load_tasks()
            self._rebuild_relationships()
        except Exception as e:
            print(f"Error loading data: {e}")
            raise

    def save_all_data(self):
        try:
            self.save_users()
            self.save_projects()
            self.save_tasks()
        except Exception as e:
            print(f"Error saving data: {e}")
            raise

    def load_users(self):
        try:
            if os.path.exists(self.users_file):
                with open(self.users_file, 'r') as f:
                    data = json.load(f)
                    for user_data in data:
                        user = User.from_dict(user_data)
                        self.users[user.id] = user
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Warning: Could not load users: {e}")
            self.users = {}

    def save_users(self):
        with open(self.users_file, 'w') as f:
            data = [user.to_dict() for user in self.users.values()]
            json.dump(data, f, indent=2)

    def load_projects(self):
        try:
            if os.path.exists(self.projects_file):
                with open(self.projects_file, 'r') as f:
                    data = json.load(f)
                    for project_data in data:
                        owner = self.users.get(project_data.get('owner_id'))
                        project = Project.from_dict(project_data, owner=owner)
                        self.projects[project.id] = project
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Warning: Could not load projects: {e}")
            self.projects = {}

    def save_projects(self):
        with open(self.projects_file, 'w') as f:
            data = [project.to_dict() for project in self.projects.values()]
            json.dump(data, f, indent=2)

    def load_tasks(self):
        try:
            if os.path.exists(self.tasks_file):
                with open(self.tasks_file, 'r') as f:
                    data = json.load(f)
                    for task_data in data:
                        assigned_to = self.users.get(task_data.get('assigned_to_id'))
                        project = self.projects.get(task_data.get('project_id'))
                        task = Task.from_dict(task_data, assigned_to=assigned_to, project=project)
                        self.tasks[task.id] = task
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Warning: Could not load tasks: {e}")
            self.tasks = {}

    def save_tasks(self):
        with open(self.tasks_file, 'w') as f:
            data = [task.to_dict() for task in self.tasks.values()]
            json.dump(data, f, indent=2)

    def _rebuild_relationships(self):
        for user in self.users.values():
            user._projects = []

        for project in self.projects.values():
            if project.owner:
                project.owner.add_project(project)

        for project in self.projects.values():
            project._tasks = []

        for task in self.tasks.values():
            if task.project:
                task.project.add_task(task)

    def add_user(self, user):
        self.users[user.id] = user

    def add_project(self, project):
        self.projects[project.id] = project

    def add_task(self, task):
        self.tasks[task.id] = task

    def get_user_by_name(self, name):
        for user in self.users.values():
            if user.name.lower() == name.lower():
                return user
        return None

    def get_project_by_title(self, title):
        for project in self.projects.values():
            if project.title.lower() == title.lower():
                return project
        return None

    def get_user_projects(self, user):
        return user.projects

    def clear_all_data(self):
        self.users = {}
        self.projects = {}
        self.tasks = {}
        User.reset_id_counter()
        Project.reset_id_counter()
        Task.reset_id_counter()
