from django.shortcuts import render, get_object_or_404
from .models import Department, Team, TeamMember, Dependency


def home(request):
    departments = Department.objects.all()
    teams = Team.objects.all()

    return render(request, 'home.html', {
        'departments': departments,
        'teams': teams
    })


def team_detail(request, team_id):
    team = get_object_or_404(Team, id=team_id)
    members = TeamMember.objects.filter(team=team)

    outgoing = Dependency.objects.filter(from_team=team)
    incoming = Dependency.objects.filter(to_team=team)

    return render(request, 'team_detail.html', {
        'team': team,
        'members': members,
        'outgoing': outgoing,
        'incoming': incoming
    })

def org_chart(request):
    departments = Department.objects.all()
    teams = Team.objects.all()
    return render(request, 'org.html', {
        'departments': departments,
        'teams': teams
    })

def search(request):
    query = request.GET.get('q')

    teams = Team.objects.all()
    departments = Department.objects.all()

    if query:
        teams = teams.filter(name__icontains=query)
        departments = departments.filter(name__icontains=query)

    return render(request, 'search.html', {
        'query': query,
        'teams': teams,
        'departments': departments
    })