class Task:
    _id_counter = 1
    VALID_STATUSES = ['pending', 'in_progress', 'completed', 'blocked']

    def __init__(self, title, status='pending', assigned_to=None, task_id=None, project=None):
        if task_id is None:
            self._id = Task._id_counter
            Task._id_counter += 1
        else:
            self._id = task_id
            if task_id >= Task._id_counter:
                Task._id_counter = task_id + 1

        self._title = title
        self._status = status if status in self.VALID_STATUSES else 'pending'
        self._assigned_to = assigned_to
        self._project = project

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
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in self.VALID_STATUSES:
            raise ValueError(f"Status must be one of {self.VALID_STATUSES}")
        self._status = value

    @property
    def assigned_to(self):
        return self._assigned_to

    @assigned_to.setter
    def assigned_to(self, value):
        self._assigned_to = value

    @property
    def project(self):
        return self._project

    @project.setter
    def project(self, value):
        self._project = value

    def mark_completed(self):
        self._status = 'completed'

    def mark_in_progress(self):
        self._status = 'in_progress'

    def mark_blocked(self):
        self._status = 'blocked'

    def to_dict(self):
        return {
            'id': self._id,
            'title': self._title,
            'status': self._status,
            'assigned_to_id': self._assigned_to.id if self._assigned_to else None,
            'project_id': self._project.id if self._project else None
        }

    @classmethod
    def from_dict(cls, data, assigned_to=None, project=None):
        task = cls(
            title=data['title'],
            status=data['status'],
            assigned_to=assigned_to,
            task_id=data['id'],
            project=project
        )
        return task

    @classmethod
    def reset_id_counter(cls):
        cls._id_counter = 1

    def __str__(self):
        assigned = self._assigned_to.name if self._assigned_to else 'Unassigned'
        project_title = self._project.title if self._project else 'None'
        return f"Task(id={self._id}, title='{self._title}', status='{self._status}', assigned_to='{assigned}', project='{project_title}')"

    def __repr__(self):
        return f"Task(id={self._id}, title='{self._title}', status='{self._status}')"
