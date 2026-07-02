from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name


class Team(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class TeamMember(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class Dependency(models.Model):
    from_team = models.ForeignKey(Team, related_name='from_team', on_delete=models.CASCADE)
    to_team = models.ForeignKey(Team, related_name='to_team', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.from_team} → {self.to_team}"

class AuditLog(models.Model):
    action = models.CharField(max_length=200)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.action