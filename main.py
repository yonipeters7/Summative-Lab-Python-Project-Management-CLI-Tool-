#!/usr/bin/env python3

import argparse
import sys
from models import User, Project, Task
from utils import DataManager, validate_email, validate_date
from utils.display import (
    display_users_table, display_projects_table, display_tasks_table,
    display_project_details, print_success, print_error, print_info
)


class ProjectManagementCLI:
    def __init__(self):
        self.data_manager = DataManager()
        self.data_manager.load_all_data()

    def add_user(self, name, email):
        if not validate_email(email):
            print_error(f"Invalid email format: {email}")
            return

        # Check if user already exists
        existing_user = self.data_manager.get_user_by_name(name)
        if existing_user:
            print_error(f"User '{name}' already exists")
            return

        user = User(name, email)
        self.data_manager.add_user(user)
        self.data_manager.save_all_data()
        print_success(f"User '{name}' added successfully (ID: {user.id})")

    def list_users(self):
        if not self.data_manager.users:
            print_info("No users found.")
            return

        display_users_table(list(self.data_manager.users.values()))

    def add_project(self, user_name, title, description, due_date=None):
        user = self.data_manager.get_user_by_name(user_name)
        if not user:
            print_error(f"User '{user_name}' not found")
            return

        if due_date and not validate_date(due_date):
            print_error("Invalid date format. Use YYYY-MM-DD")
            return

        existing_project = self.data_manager.get_project_by_title(title)
        if existing_project:
            print_error(f"Project '{title}' already exists")
            return

        project = Project(title, description, due_date, owner=user)
        user.add_project(project)
        self.data_manager.add_project(project)
        self.data_manager.save_all_data()
        print_success(f"Project '{title}' added to user '{user_name}' (ID: {project.id})")

    def list_projects(self, user_name=None):
        if user_name:
            user = self.data_manager.get_user_by_name(user_name)
            if not user:
                print_error(f"User '{user_name}' not found")
                return
            projects = user.projects
            if not projects:
                print_info(f"No projects found for user '{user_name}'.")
                return
            display_projects_table(projects, f"Projects for {user_name}")
        else:
            projects = list(self.data_manager.projects.values())
            if not projects:
                print_info("No projects found.")
                return
            display_projects_table(projects, "All Projects")

    def add_task(self, project_title, title, assigned_to=None, status='pending'):
        project = self.data_manager.get_project_by_title(project_title)
        if not project:
            print_error(f"Project '{project_title}' not found")
            return

        assigned_user = None
        if assigned_to:
            assigned_user = self.data_manager.get_user_by_name(assigned_to)
            if not assigned_user:
                print_error(f"User '{assigned_to}' not found")
                return

        if status not in Task.VALID_STATUSES:
            print_error(f"Invalid status. Must be one of: {Task.VALID_STATUSES}")
            return

        task = Task(title, status, assigned_to=assigned_user, project=project)
        project.add_task(task)
        self.data_manager.add_task(task)
        self.data_manager.save_all_data()

        assigned_info = f", assigned to {assigned_to}" if assigned_to else ""
        print_success(f"Task '{title}' added to project '{project_title}'{assigned_info} (ID: {task.id})")

    def list_tasks(self, project_title=None):
        if project_title:
            project = self.data_manager.get_project_by_title(project_title)
            if not project:
                print_error(f"Project '{project_title}' not found")
                return
            tasks = project.tasks
            if not tasks:
                print_info(f"No tasks found for project '{project_title}'.")
                return
            display_tasks_table(tasks, f"Tasks for project '{project_title}'")
        else:
            tasks = list(self.data_manager.tasks.values())
            if not tasks:
                print_info("No tasks found.")
                return
            display_tasks_table(tasks, "All Tasks")

    def complete_task(self, task_id):
        task = self.data_manager.tasks.get(task_id)
        if not task:
            print_error(f"Task with ID {task_id} not found")
            return

        task.mark_completed()
        self.data_manager.save_all_data()
        print_success(f"Task '{task.title}' marked as completed")

    def update_task_status(self, task_id, status):
        task = self.data_manager.tasks.get(task_id)
        if not task:
            print_error(f"Task with ID {task_id} not found")
            return

        if status not in Task.VALID_STATUSES:
            print_error(f"Invalid status. Must be one of: {Task.VALID_STATUSES}")
            return

        task.status = status
        self.data_manager.save_all_data()
        print_success(f"Task '{task.title}' status updated to '{status}'")

    def search_projects(self, user_name):
        self.list_projects(user_name)

    def show_project_details(self, project_title):
        project = self.data_manager.get_project_by_title(project_title)
        if not project:
            print_error(f"Project '{project_title}' not found")
            return

        display_project_details(project)


def main():
    parser = argparse.ArgumentParser(
        description='Project Management CLI Tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s add-user --name "Alex" --email "alex@example.com"
  %(prog)s add-project --user "Alex" --title "CLI Tool" --description "Build a CLI app"
  %(prog)s add-task --project "CLI Tool" --title "Implement add-task"
  %(prog)s complete-task --id 1
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add user command
    parser_add_user = subparsers.add_parser('add-user', help='Add a new user')
    parser_add_user.add_argument('--name', required=True, help='User name')
    parser_add_user.add_argument('--email', required=True, help='User email')

    # List users command
    subparsers.add_parser('list-users', help='List all users')

    # Add project command
    parser_add_project = subparsers.add_parser('add-project', help='Add a new project')
    parser_add_project.add_argument('--user', required=True, help='User name (owner)')
    parser_add_project.add_argument('--title', required=True, help='Project title')
    parser_add_project.add_argument('--description', required=True, help='Project description')
    parser_add_project.add_argument('--due-date', help='Due date (YYYY-MM-DD)')

    # List projects command
    parser_list_projects = subparsers.add_parser('list-projects', help='List all projects or projects for a user')
    parser_list_projects.add_argument('--user', help='Filter by user name')

    # Add task command
    parser_add_task = subparsers.add_parser('add-task', help='Add a new task')
    parser_add_task.add_argument('--project', required=True, help='Project title')
    parser_add_task.add_argument('--title', required=True, help='Task title')
    parser_add_task.add_argument('--assigned-to', help='User to assign task to')
    parser_add_task.add_argument('--status', default='pending', choices=Task.VALID_STATUSES, help='Task status')

    # List tasks command
    parser_list_tasks = subparsers.add_parser('list-tasks', help='List all tasks or tasks for a project')
    parser_list_tasks.add_argument('--project', help='Filter by project title')

    # Complete task command
    parser_complete_task = subparsers.add_parser('complete-task', help='Mark a task as completed')
    parser_complete_task.add_argument('--id', type=int, required=True, help='Task ID')

    # Update task status command
    parser_update_status = subparsers.add_parser('update-task-status', help='Update task status')
    parser_update_status.add_argument('--id', type=int, required=True, help='Task ID')
    parser_update_status.add_argument('--status', required=True, choices=Task.VALID_STATUSES, help='New status')

    # Search projects command
    parser_search = subparsers.add_parser('search-projects', help='Search projects by user')
    parser_search.add_argument('--user', required=True, help='User name')

    # Show project details command
    parser_details = subparsers.add_parser('show-project', help='Show detailed project information')
    parser_details.add_argument('--title', required=True, help='Project title')

    # Parse arguments
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    # Initialize CLI
    cli = ProjectManagementCLI()

    # Execute command
    try:
        if args.command == 'add-user':
            cli.add_user(args.name, args.email)
        elif args.command == 'list-users':
            cli.list_users()
        elif args.command == 'add-project':
            cli.add_project(args.user, args.title, args.description, args.due_date)
        elif args.command == 'list-projects':
            cli.list_projects(args.user)
        elif args.command == 'add-task':
            cli.add_task(args.project, args.title, args.assigned_to, args.status)
        elif args.command == 'list-tasks':
            cli.list_tasks(args.project)
        elif args.command == 'complete-task':
            cli.complete_task(args.id)
        elif args.command == 'update-task-status':
            cli.update_task_status(args.id, args.status)
        elif args.command == 'search-projects':
            cli.search_projects(args.user)
        elif args.command == 'show-project':
            cli.show_project_details(args.title)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
