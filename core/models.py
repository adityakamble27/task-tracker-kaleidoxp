from mongoengine import *
from datetime import datetime

connect('tasktracker_db')


class User(Document):
    name = StringField(required=True)
    email = StringField(required=True, unique=True)
    password = StringField(required=True)
    role = StringField(required=True)  # Admin / Member


class Team(Document):
    name = StringField(required=True)
    description = StringField()
    created_by = StringField()  # user_id
    members = ListField(StringField())  # list of user_ids


class Task(Document):
    title = StringField(required=True)
    description = StringField()
    assigned_to = StringField()  # user_id
    status = StringField(default="Pending")  # Pending / In Progress / Done
    team_id = StringField()
    created_at = DateTimeField(default=datetime.now)


class Activity(Document):
    message = StringField()
    team_id = StringField()
    created_at = DateTimeField(default=datetime.now)


class Task(Document):
    title = StringField(required=True)
    description = StringField()
    team_id = StringField()
    assigned_to = StringField()
    status = StringField(default="Pending")  # Pending, In Progress, Done
    created_at = DateTimeField(default=datetime.utcnow)

class Activity(Document):
    task_id = StringField()
    action = StringField()  # Created / Updated
    message = StringField()
    timestamp = DateTimeField(default=datetime.utcnow)