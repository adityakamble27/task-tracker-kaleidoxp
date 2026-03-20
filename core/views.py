from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import User, Team, Task
from .models import Activity
import bcrypt


@api_view(['POST'])
def register(request):
    data = request.data

    hashed_password = bcrypt.hashpw(
        data['password'].encode('utf-8'),
        bcrypt.gensalt()
    )

    user = User(
        name=data['name'],
        email=data['email'],
        password=hashed_password.decode('utf-8'),
        role=data['role']
    )
    user.save()

    return Response({"message": "User registered successfully"})


@api_view(['POST'])
def login(request):
    data = request.data

    user = User.objects(email=data['email']).first()

    if not user:
        return Response({"error": "User not found"})

    if bcrypt.checkpw(
        data['password'].encode('utf-8'),
        user.password.encode('utf-8')
    ):
        return Response({
            "message": "Login successful",
            "user_id": str(user.id),
            "role": user.role
        })
    else:
        return Response({"error": "Invalid password"})


@api_view(['POST'])
def create_team(request):
    data = request.data

    user = User.objects(id=data['user_id']).first()

    if user.role != "Admin":
        return Response({"error": "Only admin can create team"})

    team = Team(
        name=data['name'],
        description=data.get('description', ''),
        created_by=str(user.id),
        members=[str(user.id)]
    )
    team.save()

    return Response({
        "message": "Team created",
        "team_id": str(team.id)
    })


@api_view(['POST'])
def add_member(request):
    data = request.data

    user = User.objects(id=data['user_id']).first()

    if user.role != "Admin":
        return Response({"error": "Only admin can add members"})

    team = Team.objects(id=data['team_id']).first()

    team.members.append(data['member_id'])
    team.save()

    return Response({"message": "Member added"})


@api_view(['POST'])
def create_task(request):
    data = request.data or {}

    print("REQUEST DATA:", data)   # debug

    title = data.get('title')
    team_id = data.get('team_id')
    assigned_to = data.get('assigned_to')

    # 🔴 Validation (IMPORTANT)
    if not title:
        return Response({"error": "title is required"}, status=400)

    if not team_id:
        return Response({"error": "team_id is required"}, status=400)

    if not assigned_to:
        return Response({"error": "assigned_to is required"}, status=400)

    task = Task(
        title=title,
        description=data.get('description', ''),
        team_id=team_id,
        assigned_to=assigned_to
    )
    task.save()

    # activity log
    Activity(
        task_id=str(task.id),
        action="Created",
        message="Task created"
    ).save()

    return Response({
        "message": "Task created",
        "task_id": str(task.id)
    })


@api_view(['POST'])
def update_task_status(request):
    data = request.data

    task = Task.objects(id=data['task_id']).first()

    old_status = task.status
    new_status = data['status']

    if old_status == new_status:
        return Response({"message": "No change in status"})

    task.status = data['status']
    task.save()

     # Activity log
    Activity(
        task_id=str(task.id),
        action="Updated",
        message=f"Status changed from {old_status} to {task.status}"
    ).save()

    return Response({"message": "Status updated"})


@api_view(['GET'])
def get_activity(request, task_id):
    activities = Activity.objects(task_id=task_id)

    data = []
    for act in activities:
        data.append({
            "action": act.action,
            "message": act.message,
            "time": act.timestamp
        })

    return Response(data)




