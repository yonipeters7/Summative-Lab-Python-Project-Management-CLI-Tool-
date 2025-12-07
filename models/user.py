class User:
    _id_counter = 1

    def __init__(self, name, email, user_id=None):
        if user_id is None:
            self._id = User._id_counter
            User._id_counter += 1
        else:
            self._id = user_id
            if user_id >= User._id_counter:
                User._id_counter = user_id + 1

        self._name = name
        self._email = email
        self._projects = []

    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or not isinstance(value, str):
            raise ValueError("Name must be a non-empty string")
        self._name = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if not value or '@' not in value:
            raise ValueError("Email must be a valid email address")
        self._email = value

    @property
    def projects(self):
        return self._projects

    def add_project(self, project):
        if project not in self._projects:
            self._projects.append(project)

    def remove_project(self, project):
        if project in self._projects:
            self._projects.remove(project)

    def to_dict(self):
        return {
            'id': self._id,
            'name': self._name,
            'email': self._email,
            'project_ids': [p.id for p in self._projects]
        }

    @classmethod
    def from_dict(cls, data):
        user = cls(
            name=data['name'],
            email=data['email'],
            user_id=data['id']
        )
        return user

    @classmethod
    def reset_id_counter(cls):
        cls._id_counter = 1

    def __str__(self):
        return f"User(id={self._id}, name='{self._name}', email='{self._email}', projects={len(self._projects)})"

    def __repr__(self):
        return f"User(id={self._id}, name='{self._name}', email='{self._email}')"
