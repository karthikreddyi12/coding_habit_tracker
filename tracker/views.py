from django.shortcuts import render, redirect, get_object_or_404
from datetime import date, timedelta
from .models import CodingLog
from .forms import CodingLogForm
from django.contrib import messages


def dashboard(request):
    logs = CodingLog.objects.all()
    total_logs = logs.count()
    total_hours = sum(log.time_spent for log in logs)
    streak = calculate_streak()

    return render(request, 'dashboard.html', {
        'total_logs': total_logs,
        'total_hours': total_hours,
        'streak': streak
    })

# ---------- ADD LOG ----------
def add_log(request):
    if request.method == 'POST':
        form = CodingLogForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Coding log added successfully!")
            return redirect('log_list')
    else:
        form = CodingLogForm()

    return render(request, 'add_log.html', {'form': form})



# ---------- STREAK LOGIC ----------
def calculate_streak():
    logs = CodingLog.objects.all().order_by('-date')

    if not logs:
        return 0

    streak = 1
    prev_date = logs[0].date

    for log in logs[1:]:
        if prev_date - log.date == timedelta(days=1):
            streak += 1
            prev_date = log.date
        else:
            break

    return streak


# ---------- LOG LIST ----------
def log_list(request):
    logs = CodingLog.objects.all().order_by('-date')
    streak = calculate_streak()

    return render(request, 'log_list.html', {
        'logs': logs,
        'streak': streak
    })


# ---------- WEEKLY SUMMARY ----------
def weekly_summary(request):
    today = date.today()
    last_7_days = today - timedelta(days=6)

    logs = CodingLog.objects.filter(date__range=[last_7_days, today])

    total_hours = sum(log.time_spent for log in logs)
    days_coded = logs.count()

    return render(request, 'weekly_summary.html', {
        'logs': logs,
        'total_hours': total_hours,
        'days_coded': days_coded
    })


# ---------- EDIT ----------
def edit_log(request, log_id):
    log = get_object_or_404(CodingLog, id=log_id)

    if request.method == 'POST':
        form = CodingLogForm(request.POST, instance=log)
        if form.is_valid():
            form.save()
            messages.info(request, "✏️ Coding log updated successfully!")
            return redirect('log_list')
    else:
        form = CodingLogForm(instance=log)

    return render(request, 'edit_log.html', {'form': form})



# ---------- DELETE ----------
def delete_log(request, log_id):
    log = get_object_or_404(CodingLog, id=log_id)

    if request.method == 'POST':
        log.delete()
        messages.error(request, "🗑️ Coding log deleted successfully!")
        return redirect('log_list')

    return render(request, 'delete_log.html', {'log': log})


# Create your views here.
