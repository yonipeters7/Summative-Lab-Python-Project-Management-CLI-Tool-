try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.text import Text
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False

console = Console() if RICH_AVAILABLE else None


def display_users_table(users):
    if not RICH_AVAILABLE:
        print(f"\n{'ID':<5} {'Name':<20} {'Email':<30} {'Projects':<10}")
        print("-" * 70)
        for user in users:
            print(f"{user.id:<5} {user.name:<20} {user.email:<30} {len(user.projects):<10}")
        print()
        return

    table = Table(title="Users", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="cyan", width=5)
    table.add_column("Name", style="green", width=20)
    table.add_column("Email", style="yellow", width=30)
    table.add_column("Projects", style="blue", width=10)

    for user in users:
        table.add_row(
            str(user.id),
            user.name,
            user.email,
            str(len(user.projects))
        )

    console.print(table)


def display_projects_table(projects, title="Projects"):
    if not RICH_AVAILABLE:
        print(f"\n{title}:")
        print(f"{'ID':<5} {'Title':<25} {'Owner':<20} {'Due Date':<12} {'Tasks':<6} {'Complete':<10}")
        print("-" * 90)
        for project in projects:
            owner_name = project.owner.name if project.owner else 'None'
            due = project.due_date if project.due_date else 'N/A'
            print(f"{project.id:<5} {project.title:<25} {owner_name:<20} {due:<12} {len(project.tasks):<6} {project.get_completion_percentage():.1f}%")
        print()
        return

    table = Table(title=title, show_header=True, header_style="bold magenta")
    table.add_column("ID", style="cyan", width=5)
    table.add_column("Title", style="green", width=25)
    table.add_column("Owner", style="yellow", width=20)
    table.add_column("Due Date", style="blue", width=12)
    table.add_column("Tasks", style="magenta", width=6)
    table.add_column("Complete", style="green", width=10)

    for project in projects:
        owner_name = project.owner.name if project.owner else 'None'
        due = project.due_date if project.due_date else 'N/A'
        completion = f"{project.get_completion_percentage():.1f}%"

        table.add_row(
            str(project.id),
            project.title,
            owner_name,
            due,
            str(len(project.tasks)),
            completion
        )

    console.print(table)


def display_tasks_table(tasks, title="Tasks"):
    if not RICH_AVAILABLE:
        print(f"\n{title}:")
        print(f"{'ID':<5} {'Title':<30} {'Status':<15} {'Assigned To':<20} {'Project':<25}")
        print("-" * 100)
        for task in tasks:
            assigned = task.assigned_to.name if task.assigned_to else 'Unassigned'
            proj_title = task.project.title if task.project else 'None'
            print(f"{task.id:<5} {task.title:<30} {task.status:<15} {assigned:<20} {proj_title:<25}")
        print()
        return

    table = Table(title=title, show_header=True, header_style="bold magenta")
    table.add_column("ID", style="cyan", width=5)
    table.add_column("Title", style="green", width=30)
    table.add_column("Status", style="yellow", width=15)
    table.add_column("Assigned To", style="blue", width=20)
    table.add_column("Project", style="magenta", width=25)

    for task in tasks:
        assigned = task.assigned_to.name if task.assigned_to else 'Unassigned'
        proj_title = task.project.title if task.project else 'None'

        status_style = "yellow"
        if task.status == 'completed':
            status_style = "green"
        elif task.status == 'blocked':
            status_style = "red"
        elif task.status == 'in_progress':
            status_style = "blue"

        table.add_row(
            str(task.id),
            task.title,
            f"[{status_style}]{task.status}[/{status_style}]",
            assigned,
            proj_title
        )

    console.print(table)


def display_project_details(project):
    if not RICH_AVAILABLE:
        print(f"\n{'='*60}")
        print(f"Project: {project.title}")
        print(f"{'='*60}")
        print(f"ID: {project.id}")
        print(f"Description: {project.description}")
        print(f"Owner: {project.owner.name if project.owner else 'None'}")
        print(f"Due Date: {project.due_date if project.due_date else 'Not set'}")
        print(f"Completion: {project.get_completion_percentage():.1f}%")
        print(f"\nTasks ({len(project.tasks)}):")
        if project.tasks:
            display_tasks_table(project.tasks, "")
        else:
            print("No tasks yet.")
        return

    info = f"""
[bold]ID:[/bold] {project.id}
[bold]Description:[/bold] {project.description}
[bold]Owner:[/bold] {project.owner.name if project.owner else 'None'}
[bold]Due Date:[/bold] {project.due_date if project.due_date else 'Not set'}
[bold]Completion:[/bold] {project.get_completion_percentage():.1f}%
[bold]Tasks:[/bold] {len(project.tasks)}
"""

    panel = Panel(info, title=f"[bold cyan]{project.title}[/bold cyan]", border_style="green")
    console.print(panel)

    if project.tasks:
        console.print()
        display_tasks_table(project.tasks, f"Tasks for {project.title}")


def print_success(message):
    if RICH_AVAILABLE:
        console.print(f"[bold green]✓[/bold green] {message}")
    else:
        print(f"✓ {message}")


def print_error(message):
    if RICH_AVAILABLE:
        console.print(f"[bold red]✗[/bold red] {message}")
    else:
        print(f"✗ {message}")


def print_info(message):
    if RICH_AVAILABLE:
        console.print(f"[bold blue]ℹ[/bold blue] {message}")
    else:
        print(f"ℹ {message}")
