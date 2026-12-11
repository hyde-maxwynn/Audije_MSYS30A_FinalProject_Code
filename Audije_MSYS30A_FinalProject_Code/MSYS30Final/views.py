from django.shortcuts import render, redirect, get_object_or_404
from .models import Member, Role, Department

# Create your views here.

def hometable(request):
    department_objects = Department.objects.all()
    member_objects = Member.objects.all().order_by('surname')
    role_objects = Role.objects.all()

    if request.method=="POST":
        dept = request.POST.get('dept')
        
        return redirect('sort_by', dept)

    return render(request, 'MSYS30Final/hometable.html', {'members':member_objects,'roles':role_objects,'departments':department_objects})


def sort_by(request, dept):
    department = Department.objects.get(dept=dept)

    department_objects = Department.objects.all()
    relevant_roles = Role.objects.filter(departments=department).order_by('level')
    relevant_members = Member.objects.none()
    stopthis = False
    
    for roles in relevant_roles:
        current_role = roles
        members_in_role = Member.objects.filter(role=current_role).order_by('surname') # either I change this into my own algorithm or I keep it like this
        relevant_members |= members_in_role
        
    relevant_members = relevant_members.distinct()

    root_role = relevant_roles.first()

    if request.method=="POST":
        dept = request.POST.get('dept')
        if dept == 'none':
            return redirect('hometable')
        else:
            return redirect('sort_by', dept)
    
    return render(request, 'MSYS30Final/tree.html', {'members':relevant_members,'roles':relevant_roles,'departments':department_objects,'root_role':root_role,'stopthis':stopthis})
