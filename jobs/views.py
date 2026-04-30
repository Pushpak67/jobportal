from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.db.models import Q
from .models import Job, Application, Notification


# 🏠 JOB LIST
@login_required(login_url='/')
def job_list(request):
    query = request.GET.get('q', '').strip()

    if query:
        jobs = Job.objects.filter(
            Q(title__icontains=query) |
            Q(company__icontains=query)
        )
    else:
        jobs = Job.objects.all()

    return render(request, 'job_list.html', {'jobs': jobs})


# 📄 APPLY JOB
@login_required(login_url='/')
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    if request.method == "POST":
        Application.objects.create(
            user=request.user,
            job=job,
            name=request.POST.get('name', ''),
            email=request.POST.get('email', ''),
            phone=request.POST.get('phone', ''),
            resume=request.FILES.get('resume'),
            status='pending'
        )

        Notification.objects.create(
            user=request.user,
            message=f"You applied for {job.title}"
        )

        return redirect('my_applications')

    return render(request, 'apply_form.html', {'job': job})


# 📊 USER DASHBOARD
@login_required(login_url='/')
def dashboard(request):
    applications = Application.objects.filter(
        user=request.user
    ).order_by('-created_at')

    notifications = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'dashboard.html', {
        'applications': applications,
        'notifications': notifications
    })


# 📑 MY APPLICATIONS
@login_required(login_url='/')
def my_applications(request):
    applications = Application.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'my_applications.html', {
        'applications': applications
    })


# 👨‍💼 EMPLOYER DASHBOARD
@login_required(login_url='/')
def employer_dashboard(request):
    applications = Application.objects.all().order_by('-created_at')

    return render(request, 'employer_dashboard.html', {
        'applications': applications
    })


# ✅ ACCEPT APPLICATION
@login_required(login_url='/')
def accept_application(request, app_id):
    app = get_object_or_404(Application, id=app_id)

    app.status = 'accepted'
    app.save()

    Notification.objects.create(
        user=app.user,
        message=f"Accepted: {app.job.title}"
    )

    if app.email:
        send_mail(
            subject="Job Application Accepted",
            message=f"Congrats {app.name}, your application for {app.job.title} is accepted.",
            from_email="yourmail@gmail.com",
            recipient_list=[app.email],
            fail_silently=True
        )

    return redirect('employer_dashboard')


# ❌ REJECT APPLICATION
@login_required(login_url='/')
def reject_application(request, app_id):
    app = get_object_or_404(Application, id=app_id)

    app.status = 'rejected'
    app.save()

    Notification.objects.create(
        user=app.user,
        message=f"Rejected: {app.job.title}"
    )

    if app.email:
        send_mail(
            subject="Job Application Rejected",
            message=f"Sorry {app.name}, your application for {app.job.title} was rejected.",
            from_email="yourmail@gmail.com",
            recipient_list=[app.email],
            fail_silently=True
        )

    return redirect('employer_dashboard')


# 🔔 NOTIFICATIONS
@login_required(login_url='/')
def notifications_view(request):
    notifications = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'notifications.html', {
        'notifications': notifications
    })

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from .models import Application

@login_required
def update_application_status(request, app_id, status):
    app = get_object_or_404(Application, id=app_id)

    # Optional: restrict to admin or job owner
    if request.user.is_staff:
        app.status = status
        app.save()
        
        return redirect('my_applications')  # change if needed

@login_required
def notifications(request):
    notes = Notification.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'notifications.html', {'notifications': notes})

from django.views.decorators.http import require_POST

@require_POST
@login_required
def update_status(request, app_id, status):
    app = get_object_or_404(Application, id=app_id)

    if status in ['accepted', 'rejected']:
        app.status = status
        app.save()

    return redirect('my_applications')

