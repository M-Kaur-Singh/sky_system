from django.contrib import admin
from .models import Department, Team, TeamMember, Dependency, AuditLog

admin.site.register(Department)
admin.site.register(Team)
admin.site.register(TeamMember)
admin.site.register(Dependency)
admin.site.register(AuditLog)