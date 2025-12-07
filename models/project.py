from datetime import datetime

class Project:
    _id_counter = 1

    def __init__(self, title, description, due_date=None, project_id=None, owner=None):
        if project_id is None:
            self._id = Project._id_counter
            Project._id_counter += 1
        else:
            self._id = project_id
            if project_id >= Project._id_counter:
                Project._id_counter = project_id + 1

        self._title = title
        self._description = description
        self._due_date = due_date
        self._owner = owner
        self._tasks = []
        self._contributors = []

    @property
    def id(self):
        return self._id

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value or not isinstance(value, str):
            raise ValueError("Title must be a non-empty string")
        self._title = value

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if not isinstance(value, str):
            raise ValueError("Description must be a string")
        self._description = value

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        if value:
            try:
                datetime.strptime(value, '%Y-%m-%d')
            except ValueError:
                raise ValueError("Due date must be in YYYY-MM-DD format")
        self._due_date = value

    @property
    def owner(self):
        return self._owner

    @owner.setter
    def owner(self, value):
        self._owner = value

    @property
    def tasks(self):
        return self._tasks

    @property
    def contributors(self):
        return self._contributors

    def add_task(self, task):
        if task not in self._tasks:
            self._tasks.append(task)
            task.project = self

    def remove_task(self, task):
        if task in self._tasks:
            self._tasks.remove(task)

    def add_contributor(self, user):
        if user not in self._contributors:
            self._contributors.append(user)

    def remove_contributor(self, user):
        if user in self._contributors:
            self._contributors.remove(user)

    def get_completion_percentage(self):
        if not self._tasks:
            return 0.0
        completed = sum(1 for task in self._tasks if task.status == 'completed')
        return (completed / len(self._tasks)) * 100

    def to_dict(self):
        return {
            'id': self._id,
            'title': self._title,
            'description': self._description,
            'due_date': self._due_date,
            'owner_id': self._owner.id if self._owner else None,
            'task_ids': [t.id for t in self._tasks],
            'contributor_ids': [c.id for c in self._contributors]
        }

    @classmethod
    def from_dict(cls, data, owner=None):
        project = cls(
            title=data['title'],
            description=data['description'],
            due_date=data.get('due_date'),
            project_id=data['id'],
            owner=owner
        )
        return project

    @classmethod
    def reset_id_counter(cls):
        cls._id_counter = 1

    def __str__(self):
        owner_name = self._owner.name if self._owner else 'None'
        return f"Project(id={self._id}, title='{self._title}', owner='{owner_name}', tasks={len(self._tasks)}, completion={self.get_completion_percentage():.1f}%)"

    def __repr__(self):
        return f"Project(id={self._id}, title='{self._title}')"
