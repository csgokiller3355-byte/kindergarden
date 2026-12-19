from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.db.models import Count, Q, Sum
from django.db.models.functions import TruncMonth
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt, ensure_csrf_cookie
from datetime import date, datetime, timedelta
from django.utils import timezone
import json
from .forms import RegisterForm, LoginForm
from .models import User, Attendance, ProjectGrade, CustomMiniGame, Homework, ProjectInitiative, ProjectInitiativeMember, Feedback, DiscussionQuestion, DiscussionAnswer, CalendarTask, UserDocument, InitiativeSection, CursorStyle, ShopItem, SchoolClass, ChatMessage
from .signals import seed_user_dashboard_data, seed_homework_for_user, seed_project_initiatives, seed_feedbacks, seed_faqs, seed_shop_items, seed_materials


def landing_page(request):
    """Render the single-page landing page for Детский сад 190-й."""
    return render(request, 'landing.html')


def main(request):
    """Render the login/registration page (moved from home to /main/)."""
    if request.user.is_authenticated:
        # Role-based routing for already-authenticated users
        if request.user.is_superuser or request.user.role == 'admin':
            return redirect('admin_panel')
        elif request.user.role == 'teacher':
            return redirect('teacher_dashboard')
        else:
            return redirect('dashboard')

    error_message = None
    success_message = None

    if request.method == 'POST':
        # Determine which form was submitted based on the action
        if 'login_action' in request.POST:
            # Login flow
            form = LoginForm(request.POST)
            if form.is_valid():
                username = form.cleaned_data['username']
                password = form.cleaned_data['password']
                user = authenticate(request, username=username, password=password)
                if user is not None:
                    login(request, user)
                    messages.success(request, f'Добро пожаловать, {user.username}!')
                    # Role-based routing after login
                    if user.is_superuser or user.role == 'admin':
                        return redirect('admin_panel')
                    elif user.role == 'teacher':
                        return redirect('teacher_dashboard')
                    else:
                        return redirect('dashboard')
                else:
                    error_message = "Неверный логин или пароль"
            else:
                error_message = "Пожалуйста, заполните все поля корректно."
        elif 'register_action' in request.POST:
            # Registration flow
            form = RegisterForm(request.POST)
            if form.is_valid():
                user = form.save()
                messages.success(request, f'Аккаунт "{user.username}" успешно создан! Теперь вы можете войти.')
                return render(request, 'index.html', {'success': 'Аккаунт успешно создан! Теперь вы можете войти.'})
            else:
                error_message = "Ошибка при регистрации. Проверьте данные и попробуйте снова."
                return render(request, 'index.html', {'register_form': form, 'error': error_message, 'active_tab': 'register'})

    if request.method == 'GET':
        login_form = LoginForm()
        register_form = RegisterForm()
        return render(request, 'index.html', {
            'login_form': login_form,
            'register_form': register_form,
            'error': error_message,
            'success': success_message,
        })

    return render(request, 'index.html', {
        'login_form': LoginForm(),
        'register_form': RegisterForm(),
        'error': error_message,
        'success': success_message,
    })


def register(request):
    """Handle user registration via dedicated URL."""
    if request.user.is_authenticated:
        # Role-based routing for already-authenticated users
        if request.user.is_superuser or request.user.role == 'admin':
            return redirect('admin_panel')
        elif request.user.role == 'teacher':
            return redirect('teacher_dashboard')
        else:
            return redirect('dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'Аккаунт "{user.username}" успешно создан! Теперь вы можете войти.')
            return redirect('main')
        else:
            messages.error(request, 'Ошибка при регистрации. Проверьте данные.')
    else:
        form = RegisterForm()

    return render(request, 'index.html', {'register_form': form, 'active_tab': 'register'})


def user_logout(request):
    """Log out the current user."""
    logout(request)
    messages.success(request, 'Вы успешно вышли из системы.')
    return redirect('main')

@ensure_csrf_cookie
def dashboard_view(request):
    """Render the student dashboard page with real data from the database."""
    user = request.user
    is_guest = request.session.get('is_guest', False)
    test_view_as = request.GET.get('test_view', '')

    # If not authenticated and not guest, redirect to login
    if not user.is_authenticated and not is_guest:
        return redirect('main')

    # Block teachers from accessing the student dashboard unless in test-view mode
    if user.is_authenticated and user.role == 'teacher' and test_view_as != 'student':
        return redirect('teacher_dashboard')

    # Block admins from accessing the student dashboard unless in test-view mode
    if user.is_authenticated and (user.is_superuser or user.role == 'admin') and test_view_as != 'student':
        return redirect('admin_panel')

    # For guest mode, create a virtual user-like object
    if is_guest:
        # Pass a minimal context for guest browsing
        return render_guest_dashboard(request)

    # --- Auto-seed data if user has no attendance or grade records ---
    # This ensures users registered before signals were added (or whose data
    # was deleted) still see fully populated dashboard charts on visit.
    seed_user_dashboard_data(user)
    seed_homework_for_user(user)
    seed_project_initiatives()
    seed_feedbacks()
    seed_faqs()
    seed_shop_items()
    seed_materials()

    # Refresh user instance from database in case seeding updated XP/rank
    user = User.objects.get(pk=user.pk)

    # --- XP & Rank data ---
    user_xp = user.xp
    user_rank = user.rank
    user_max_xp = user.max_xp
    xp_percentage = user.get_xp_percentage()
    next_rank_name = user.get_next_rank_name()

    # --- Attendance statistics ---
    attendances = Attendance.objects.filter(user=user)
    total_sessions = attendances.count()
    present_count = attendances.filter(status='present').count()
    late_count = attendances.filter(status='late').count()
    absent_count = attendances.filter(status='absent').count()

    if total_sessions > 0:
        present_pct = round((present_count / total_sessions) * 100)
        late_pct = round((late_count / total_sessions) * 100)
        absent_pct = round((absent_count / total_sessions) * 100)
        attendance_rate = present_pct  # main ring percentage
    else:
        present_pct = 0
        late_pct = 0
        absent_pct = 0
        attendance_rate = 0

    # --- Project grades analytics ---
    grades = ProjectGrade.objects.filter(user=user).order_by('session_date')
    total_grades = grades.count()

    # Grade distribution
    grade_5_count = grades.filter(grade=5).count()
    grade_4_count = grades.filter(grade=4).count()
    grade_3_count = grades.filter(grade=3).count()
    grade_2_count = grades.filter(grade=2).count()

    if total_grades > 0:
        grade_5_pct = round((grade_5_count / total_grades) * 100)
        grade_4_pct = round((grade_4_count / total_grades) * 100)
        grade_3_pct = round((grade_3_count / total_grades) * 100)
        grade_2_pct = round((grade_2_count / total_grades) * 100)
    else:
        grade_5_pct = 0
        grade_4_pct = 0
        grade_3_pct = 0
        grade_2_pct = 0

    # Group grades by session date for bar chart
    grade_by_session = []
    for g in grades:
        grade_by_session.append({
            'date': g.session_date,
            'project_name': g.project_name,
            'grade': g.grade,
            'xp_earned': g.xp_earned,
        })

    # Build chart data: group by date, each date may have 1-2 projects
    chart_data = {}
    for item in grade_by_session:
        d = str(item['date'])
        if d not in chart_data:
            chart_data[d] = {'date': item['date'], 'grades': []}
        chart_data[d]['grades'].append(item['grade'])

    chart_columns = list(chart_data.values())

    # --- Stream Ranking (Рейтинг потока) — top users by XP ---
    # Fetch all active users sorted by XP descending, excluding the current user
    stream_ranking_others = []
    for u in User.objects.filter(is_active=True).order_by('-xp', 'id').exclude(id=user.id)[:2]:
        att_total = Attendance.objects.filter(user=u).count()
        att_present = Attendance.objects.filter(user=u, status='present').count()
        att_rate = round((att_present / att_total) * 100) if att_total > 0 else 0
        stream_ranking_others.append({
            'user': u,
            'full_name': u.get_full_name() or u.username,
            'xp': u.xp,
            'rank': u.rank,
            'attendance_rate': att_rate,
        })

    # --- Group Ranking (Рейтинг группы) — top users by attendance rate ---
    # Compute attendance rate for all active users, sorted by rate descending
    group_ranking_others = []
    all_users_for_group = User.objects.filter(is_active=True).exclude(id=user.id)
    user_attendance_rates = []
    for u in all_users_for_group:
        att_total = Attendance.objects.filter(user=u).count()
        att_present = Attendance.objects.filter(user=u, status='present').count()
        rate = round((att_present / att_total) * 100) if att_total > 0 else 0
        user_attendance_rates.append({
            'user': u,
            'full_name': u.get_full_name() or u.username,
            'rank': u.rank,
            'attendance_rate': rate,
            'xp': u.xp,
        })
    # Sort by attendance rate descending, then by XP descending as tiebreaker
    user_attendance_rates.sort(key=lambda x: (x['attendance_rate'], x['xp']), reverse=True)
    group_ranking_others = user_attendance_rates[:2]

    # --- Homework data ---
    homeworks = Homework.objects.filter(user=user)
    homework_checking = homeworks.filter(status='checking')
    homework_graded = homeworks.filter(status='graded')
    homework_process = homeworks.filter(status='process')

    # --- School Classes data ---
    school_classes = SchoolClass.objects.all().prefetch_related('students', 'teacher')

    context = {
        'user': user,
        'is_guest': False,
        'test_view': test_view_as,
        # XP & Rank
        'user_xp': user_xp,
        'user_rank': user_rank,
        'user_max_xp': user_max_xp,
        'xp_percentage': xp_percentage,
        'next_rank_name': next_rank_name,
        # Attendance
        'total_sessions': total_sessions,
        'present_count': present_count,
        'late_count': late_count,
        'absent_count': absent_count,
        'present_pct': present_pct,
        'late_pct': late_pct,
        'absent_pct': absent_pct,
        'attendance_rate': attendance_rate,
        # Grades
        'grades': grades,
        'total_grades': total_grades,
        'grade_5_count': grade_5_count,
        'grade_4_count': grade_4_count,
        'grade_3_count': grade_3_count,
        'grade_2_count': grade_2_count,
        'grade_5_pct': grade_5_pct,
        'grade_4_pct': grade_4_pct,
        'grade_3_pct': grade_3_pct,
        'grade_2_pct': grade_2_pct,
        'chart_columns': chart_columns,
        # Rankings
        'stream_ranking_others': stream_ranking_others,
        'group_ranking_others': group_ranking_others,
        # Homework
        'homework_checking': homework_checking,
        'homework_graded': homework_graded,
        'homework_process': homework_process,
        'homework_checking_count': homework_checking.count(),
        'homework_graded_count': homework_graded.count(),
        'homework_process_count': homework_process.count(),
        # School Classes
        'school_classes': school_classes,
    }
    return render(request, 'dashboard.html', context)


@staff_member_required
def admin_panel_view(request):
    """Render the custom admin panel with all users and their dashboard stats."""
    users = User.objects.all().prefetch_related('attendances', 'project_grades')

    # Build user data with stats
    user_list = []
    for u in users:
        is_student = u.role == 'student'

        if is_student:
            attendances = u.attendances.all()
            grades = u.project_grades.all()
            total_att = attendances.count()
            present_count = attendances.filter(status='present').count()
            late_count = attendances.filter(status='late').count()
            absent_count = attendances.filter(status='absent').count()
            attendance_rate = round((present_count / total_att) * 100) if total_att > 0 else 0

            total_grades = grades.count()
            avg_grade = round(grades.aggregate(avg=Sum('grade'))['avg'] / total_grades, 1) if total_grades > 0 else 0
            total_xp_earned = grades.aggregate(total=Sum('xp_earned'))['total'] or 0
        else:
            # Teachers and admins — no student metrics
            total_att = 0
            present_count = 0
            late_count = 0
            absent_count = 0
            attendance_rate = 0
            total_grades = 0
            avg_grade = 0
            total_xp_earned = 0

        user_list.append({
            'id': u.id,
            'username': u.username,
            'email': u.email,
            'full_name': u.get_full_name() or u.username,
            'xp': u.xp if is_student else None,
            'rank': u.rank if is_student else None,
            'role': u.role,
            'max_xp': u.max_xp,
            'is_staff': u.is_staff,
            'is_active': u.is_active,
            'date_joined': u.date_joined.strftime('%Y-%m-%d'),
            'attendance_rate': attendance_rate if is_student else None,
            'present_count': present_count if is_student else None,
            'late_count': late_count if is_student else None,
            'absent_count': absent_count if is_student else None,
            'total_attendances': total_att,
            'total_grades': total_grades if is_student else None,
            'avg_grade': avg_grade if is_student else None,
            'total_xp_earned': total_xp_earned,
        })

    # KPI stats
    total_users = users.count()
    active_users = users.filter(is_active=True).count()
    total_attendance_records = Attendance.objects.count()
    total_grade_records = ProjectGrade.objects.count()

    context = {
        'users': user_list,
        'total_users': total_users,
        'active_users': active_users,
        'total_attendance_records': total_attendance_records,
        'total_grade_records': total_grade_records,
    }
    return render(request, 'admin_panel.html', context)


@staff_member_required
@require_POST
def admin_update_user(request):
    """Update a user's XP, rank, max_xp, is_active, is_staff via AJAX."""
    try:
        data = json.loads(request.body)
        user_id = data.get('user_id')
        user = get_object_or_404(User, id=user_id)

        if 'xp' in data:
            user.xp = int(data['xp'])
        if 'rank' in data:
            user.rank = data['rank']
        if 'max_xp' in data:
            user.max_xp = int(data['max_xp'])
        if 'is_active' in data:
            user.is_active = bool(data['is_active'])
        if 'is_staff' in data:
            user.is_staff = bool(data['is_staff'])
        if 'first_name' in data:
            user.first_name = data['first_name']
        if 'last_name' in data:
            user.last_name = data['last_name']
        if 'email' in data:
            user.email = data['email']

        user.save()
        return JsonResponse({'status': 'ok', 'message': f'User {user.username} updated successfully.'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_update_attendance(request):
    """Create or update an attendance record via AJAX."""
    try:
        data = json.loads(request.body)
        user_id = data.get('user_id')
        user = get_object_or_404(User, id=user_id)

        if 'attendance_id' in data and data['attendance_id']:
            # Update existing
            attendance = get_object_or_404(Attendance, id=data['attendance_id'], user=user)
        else:
            # Create new
            attendance = Attendance(user=user)

        if 'date' in data:
            attendance.date = data['date']
        if 'status' in data:
            attendance.status = data['status']
        if 'session_name' in data:
            attendance.session_name = data['session_name']

        attendance.save()
        return JsonResponse({'status': 'ok', 'message': 'Attendance record updated.', 'id': attendance.id})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_delete_attendance(request):
    """Delete an attendance record via AJAX."""
    try:
        data = json.loads(request.body)
        attendance = get_object_or_404(Attendance, id=data.get('attendance_id'))
        attendance.delete()
        return JsonResponse({'status': 'ok', 'message': 'Attendance record deleted.'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_update_grade(request):
    """Create or update a project grade record via AJAX."""
    try:
        data = json.loads(request.body)
        user_id = data.get('user_id')
        user = get_object_or_404(User, id=user_id)

        if 'grade_id' in data and data['grade_id']:
            # Update existing
            grade = get_object_or_404(ProjectGrade, id=data['grade_id'], user=user)
        else:
            # Create new
            grade = ProjectGrade(user=user)

        if 'project_name' in data:
            grade.project_name = data['project_name']
        if 'grade' in data:
            grade.grade = int(data['grade'])
        if 'session_date' in data:
            grade.session_date = data['session_date']
        if 'xp_earned' in data:
            grade.xp_earned = int(data['xp_earned'])

        grade.save()
        return JsonResponse({'status': 'ok', 'message': 'Grade record updated.', 'id': grade.id})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_delete_grade(request):
    """Delete a project grade record via AJAX."""
    try:
        data = json.loads(request.body)
        grade = get_object_or_404(ProjectGrade, id=data.get('grade_id'))
        grade.delete()
        return JsonResponse({'status': 'ok', 'message': 'Grade record deleted.'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
def admin_user_detail(request, user_id):
    """Return detailed data for a specific user (attendance + grades) as JSON."""
    try:
        user = get_object_or_404(User, id=user_id)
        attendances = Attendance.objects.filter(user=user).order_by('-date').values(
            'id', 'date', 'status', 'session_name'
        )
        grades = ProjectGrade.objects.filter(user=user).order_by('-session_date').values(
            'id', 'project_name', 'grade', 'session_date', 'xp_earned'
        )
        return JsonResponse({
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'xp': user.xp,
                'rank': user.rank,
                'max_xp': user.max_xp,
                'is_active': user.is_active,
                'is_staff': user.is_staff,
            },
            'attendances': list(attendances),
            'grades': list(grades),
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
@require_POST
def save_custom_game(request):
    """Save a custom mini-game to a specific slot for the logged-in user (dynamic slots).
    Supports is_public flag for community sharing."""
    try:
        data = json.loads(request.body)
        slot_number = int(data.get('slot_number', 1))
        if slot_number < 1:
            return JsonResponse({'status': 'error', 'message': 'Номер слота должен быть положительным числом.'}, status=400)

        title = data.get('title', 'Моя игра')
        html_code = data.get('html_code', '')
        css_code = data.get('css_code', '')
        js_code = data.get('js_code', '')
        is_public = bool(data.get('is_public', False))

        game, created = CustomMiniGame.objects.update_or_create(
            user=request.user,
            slot_number=slot_number,
            defaults={
                'title': title,
                'html_code': html_code,
                'css_code': css_code,
                'js_code': js_code,
                'is_public': is_public,
            }
        )

        visibility = 'публичная' if is_public else 'частная'
        return JsonResponse({
            'status': 'ok',
            'message': f'Игра "{title}" сохранена в слот {slot_number}! ({visibility})',
            'slot_number': slot_number,
            'is_public': is_public,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
def load_custom_games(request):
    """Return all saved custom mini-game slots for the current user as JSON."""
    try:
        games = CustomMiniGame.objects.filter(user=request.user).order_by('slot_number')
        slots = {}
        for game in games:
            slots[str(game.slot_number)] = {
                'slot_number': game.slot_number,
                'title': game.title,
                'html_code': game.html_code,
                'css_code': game.css_code,
                'js_code': game.js_code,
                'is_public': game.is_public,
                'updated_at': game.updated_at.isoformat(),
            }
        return JsonResponse({'status': 'ok', 'slots': slots})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
@require_POST
def load_custom_game_slot(request):
    """Load a specific slot's code into the editor via AJAX (dynamic slots)."""
    try:
        data = json.loads(request.body)
        slot_number = int(data.get('slot_number', 1))
        if slot_number < 1:
            return JsonResponse({'status': 'error', 'message': 'Неверный номер слота.'}, status=400)

        game = CustomMiniGame.objects.filter(user=request.user, slot_number=slot_number).first()
        if not game:
            return JsonResponse({'status': 'empty', 'message': f'Слот {slot_number} пуст.'})

        return JsonResponse({
            'status': 'ok',
            'slot_number': game.slot_number,
            'title': game.title,
            'html_code': game.html_code,
            'css_code': game.css_code,
            'js_code': game.js_code,
            'is_public': game.is_public,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
@require_POST
def submit_feedback(request):
    """Submit a new feedback entry via AJAX."""
    try:
        data = json.loads(request.body)
        text = data.get('text', '').strip()
        if not text:
            return JsonResponse({'status': 'error', 'message': 'Текст отзыва не может быть пустым.'}, status=400)

        feedback = Feedback.objects.create(user=request.user, text=text)
        return JsonResponse({
            'status': 'ok',
            'message': 'Отзыв успешно отправлен!',
            'id': feedback.id,
            'user_name': request.user.get_full_name() or request.user.username,
            'text': text,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
def get_feedback_replies(request):
    """Get admin replies for the current user's feedback items."""
    try:
        feedbacks = Feedback.objects.filter(
            user=request.user
        ).exclude(admin_reply='').exclude(admin_reply__isnull=True).order_by('-replied_at')

        replies = []
        for fb in feedbacks:
            replies.append({
                'id': fb.id,
                'feedback_text': fb.text[:100],
                'admin_reply': fb.admin_reply,
                'replied_at': fb.replied_at.isoformat() if fb.replied_at else None,
            })

        return JsonResponse({
            'status': 'ok',
            'count': len(replies),
            'replies': replies,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
@require_POST
def join_project_initiative(request):
    """Join a project initiative via AJAX."""
    try:
        data = json.loads(request.body)
        initiative_id = data.get('initiative_id')
        initiative = get_object_or_404(ProjectInitiative, id=initiative_id)

        # Check if already a member
        if ProjectInitiativeMember.objects.filter(initiative=initiative, user=request.user).exists():
            return JsonResponse({'status': 'error', 'message': 'Вы уже участвуете в этом проекте.'}, status=400)

        # Check if full
        if initiative.current_members >= initiative.max_members:
            return JsonResponse({'status': 'error', 'message': 'В проекте нет свободных мест.'}, status=400)

        # Add membership
        ProjectInitiativeMember.objects.create(initiative=initiative, user=request.user)
        initiative.current_members += 1
        initiative.save(update_fields=['current_members'])

        return JsonResponse({
            'status': 'ok',
            'message': f'Вы присоединились к проекту "{initiative.title}"!',
            'current_members': initiative.current_members,
            'max_members': initiative.max_members,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
@require_POST
def create_project_initiative(request):
    """Create a new project initiative via AJAX."""
    try:
        data = json.loads(request.body)
        title = data.get('title', '').strip()
        description = data.get('description', '').strip()
        max_members = int(data.get('max_members', 10))
        sections_data = data.get('sections', [])

        if not title:
            return JsonResponse({'status': 'error', 'message': 'Название проекта не может быть пустым.'}, status=400)

        initiative = ProjectInitiative.objects.create(
            user=request.user,
            title=title,
            description=description,
            current_members=1,
            max_members=max_members,
        )

        # Create sections
        for index, s in enumerate(sections_data):
            s_title = s.get('title', '').strip()
            s_content = s.get('content', '').strip()
            if s_title and s_content:
                InitiativeSection.objects.create(
                    initiative=initiative,
                    title=s_title,
                    content=s_content,
                    order=index
                )

        return JsonResponse({
            'status': 'ok',
            'message': f'Проект "{title}" успешно создан!',
            'id': initiative.id,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
@require_POST
def add_calendar_task(request):
    """Add a new custom task to the user's calendar."""
    try:
        data = json.loads(request.body)
        title = data.get('title')
        task_date = data.get('date')
        description = data.get('description', '')

        if not title or not task_date:
            return JsonResponse({'status': 'error', 'message': 'Название и дата обязательны.'}, status=400)

        CalendarTask.objects.create(
            user=request.user,
            title=title,
            date=task_date,
            description=description
        )
        return JsonResponse({'status': 'ok', 'message': 'Задача успешно добавлена!'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
def calendar_events(request):
    """Return calendar events (attendance, homework deadlines, project grades) for a given month/year as JSON."""
    try:
        year = int(request.GET.get('year', 0))
        month = int(request.GET.get('month', 0))  # 1-based month

        if not year or not month or month < 1 or month > 12:
            return JsonResponse({'status': 'error', 'message': 'Неверные параметры даты.'}, status=400)

        # Date range for the selected month
        from datetime import date as date_obj
        month_start = date_obj(year, month, 1)
        if month == 12:
            month_end = date_obj(year + 1, 1, 1)
        else:
            month_end = date_obj(year, month + 1, 1)

        events = []

        # 1. Attendance records for this month
        attendances = Attendance.objects.filter(
            user=request.user,
            date__gte=month_start,
            date__lt=month_end
        ).order_by('date')

        for att in attendances:
            events.append({
                'date': att.date.isoformat(),
                'type': 'attendance',
                'status': att.status,  # 'present', 'late', 'absent'
                'title': att.session_name or 'Занятие',
            })

        # 2. Homework deadlines for this month
        homeworks = Homework.objects.filter(
            user=request.user,
            deadline__gte=month_start,
            deadline__lt=month_end
        ).order_by('deadline')

        for hw in homeworks:
            events.append({
                'date': hw.deadline.date().isoformat(),
                'type': 'homework',
                'title': hw.title,
                'status': hw.status,  # 'checking', 'graded', 'process'
                'grade': hw.grade,
            })

        # 3. Project grades (session dates) for this month
        grades = ProjectGrade.objects.filter(
            user=request.user,
            session_date__gte=month_start,
            session_date__lt=month_end
        ).order_by('session_date')

        for g in grades:
            events.append({
                'date': g.session_date.isoformat(),
                'type': 'grade',
                'title': g.project_name,
                'grade': g.grade,
                'xp_earned': g.xp_earned,
            })

        # 4. Custom Calendar Tasks for this month
        tasks = CalendarTask.objects.filter(
            user=request.user,
            date__gte=month_start,
            date__lt=month_end
        ).order_by('date')

        for task in tasks:
            events.append({
                'date': task.date.isoformat(),
                'type': 'custom_task',
                'title': task.title,
                'description': task.description,
            })

        return JsonResponse({'status': 'ok', 'events': events})

    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
def support_chat_view(request):
    """Render the support chat page for users to contact the developer."""
    return render(request, 'support_chat.html', {'user': request.user})


import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from google_drive import upload_file_to_drive


@login_required
@require_POST
def ask_question(request):
    """API endpoint to submit a new question."""
    try:
        data = json.loads(request.body)
        title = data.get('title')
        content = data.get('content')

        if not title or not content:
            return JsonResponse({'status': 'error', 'message': 'Title and content are required'}, status=400)

        question = DiscussionQuestion.objects.create(
            user=request.user,
            title=title,
            content=content
        )
        return JsonResponse({
            'status': 'ok',
            'question': {
                'id': question.id,
                'title': question.title,
                'content': question.content,
                'user': question.user.get_full_name() or question.user.username,
                'created_at': question.created_at.strftime('%Y-%m-%d %H:%M')
            }
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=500)


@login_required
@require_POST
def answer_question(request):
    """API endpoint to submit an answer to a question.
    Staff/teacher answers are automatically marked as official (pinned at top)."""
    try:
        data = json.loads(request.body)
        question_id = data.get('question_id')
        content = data.get('answer_text')

        if not question_id or not content:
            return JsonResponse({'status': 'error', 'message': 'Question ID and answer text are required'}, status=400)

        question = DiscussionQuestion.objects.get(id=question_id)
        answer = DiscussionAnswer.objects.create(
            question=question,
            user=request.user,
            content=content,
            is_official=request.user.is_staff
        )
        return JsonResponse({
            'status': 'ok',
            'answer': {
                'id': answer.id,
                'content': answer.content,
                'user': answer.user.get_full_name() or answer.user.username,
                'is_official': answer.is_official,
                'created_at': answer.created_at.strftime('%Y-%m-%d %H:%M')
            }
        })
    except DiscussionQuestion.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'Question not found'}, status=404)
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=500)


@staff_member_required
def admin_get_all_feedback(request):
    """Return all feedback entries for the admin inbox as JSON.
    NOTE: This endpoint queries ONLY the Feedback model (support chat messages).
    Q&A items (DiscussionQuestion/DiscussionAnswer) are intentionally excluded
    and belong to the dashboard 'Вопросы и ответы' section, not this inbox."""
    try:
        feedbacks = Feedback.objects.all().select_related('user').order_by('-created_at')
        items = []
        for fb in feedbacks:
            items.append({
                'id': fb.id,
                'user_id': fb.user.id,
                'user_name': fb.user.get_full_name() or fb.user.username,
                'user_email': fb.user.email,
                'text': fb.text,
                'admin_reply': fb.admin_reply,
                'replied_at': fb.replied_at.isoformat() if fb.replied_at else None,
                'created_at': fb.created_at.isoformat(),
                'has_reply': bool(fb.admin_reply),
            })
        return JsonResponse({'status': 'ok', 'count': len(items), 'feedbacks': items})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_reply_to_feedback(request):
    """Admin replies to a feedback entry. Updates admin_reply and replied_at."""
    try:
        data = json.loads(request.body)
        feedback_id = data.get('feedback_id')
        reply_text = data.get('reply_text', '').strip()

        if not feedback_id:
            return JsonResponse({'status': 'error', 'message': 'feedback_id is required.'}, status=400)

        feedback = get_object_or_404(Feedback, id=feedback_id)

        if reply_text:
            feedback.admin_reply = reply_text
            feedback.replied_at = timezone.now()
            feedback.save(update_fields=['admin_reply', 'replied_at'])
            return JsonResponse({
                'status': 'ok',
                'message': f'Ответ отправлен пользователю {feedback.user.get_full_name() or feedback.user.username}!',
            })
        else:
            return JsonResponse({'status': 'error', 'message': 'Текст ответа не может быть пустым.'}, status=400)
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


def upload_view(request):
    if request.method == 'POST' and request.FILES.get('pdf_file'):
        uploaded_file = request.FILES['pdf_file']

        # Загружаем на Google Диск
        drive_res = upload_file_to_drive(
            file_obj=uploaded_file,
            filename=uploaded_file.name,
            mime_type=uploaded_file.content_type
        )

        # Сохраняем информацию в базу данных Django
        UserDocument.objects.create(
            title=uploaded_file.name,
            file_id=drive_res.get('id'),
            file_url=drive_res.get('webViewLink')
        )

        return redirect('success_url')

    return render(request, 'upload_template.html')


# =============================================================================
# Cursor Style API Endpoints
# =============================================================================

@login_required
@require_POST
def save_cursor_style(request):
    """Save a custom cursor CSS style for the logged-in user."""
    try:
        data = json.loads(request.body)
        name = data.get('name', '').strip()
        css_code = data.get('css_code', '').strip()
        is_public = bool(data.get('is_public', False))

        if not name:
            return JsonResponse({'status': 'error', 'message': 'Название курсора не может быть пустым.'}, status=400)
        if not css_code:
            return JsonResponse({'status': 'error', 'message': 'CSS-код не может быть пустым.'}, status=400)

        cursor = CursorStyle.objects.create(
            user=request.user,
            name=name,
            css_code=css_code,
            is_public=is_public,
        )
        return JsonResponse({
            'status': 'ok',
            'message': f'Курсор "{name}" сохранён!',
            'id': cursor.id,
            'is_public': is_public,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
def get_my_cursor_styles(request):
    """Return all cursor styles created by the current user."""
    try:
        cursors = CursorStyle.objects.filter(user=request.user).order_by('-created_at')
        items = []
        for c in cursors:
            items.append({
                'id': c.id,
                'name': c.name,
                'css_code': c.css_code,
                'is_public': c.is_public,
                'created_at': c.created_at.isoformat(),
            })
        return JsonResponse({'status': 'ok', 'count': len(items), 'cursors': items})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
def get_public_cursor_styles(request):
    """Return all publicly shared cursor styles from the community."""
    try:
        cursors = CursorStyle.objects.filter(is_public=True).select_related('user').order_by('-created_at')
        items = []
        for c in cursors:
            items.append({
                'id': c.id,
                'name': c.name,
                'css_code': c.css_code,
                'creator': c.user.get_full_name() or c.user.username,
                'created_at': c.created_at.isoformat(),
            })
        return JsonResponse({'status': 'ok', 'count': len(items), 'cursors': items})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
@require_POST
def apply_cursor_style(request):
    """Apply a cursor style (own or from community) — saves a copy to user's styles."""
    try:
        data = json.loads(request.body)
        cursor_id = data.get('cursor_id')

        if not cursor_id:
            return JsonResponse({'status': 'error', 'message': 'ID курсора не указан.'}, status=400)

        cursor = get_object_or_404(CursorStyle, id=cursor_id)
        # Save a copy to the user's styles so they can edit it
        user_cursor = CursorStyle.objects.create(
            user=request.user,
            name=f"{cursor.name} (копия)",
            css_code=cursor.css_code,
            is_public=False,
        )
        return JsonResponse({
            'status': 'ok',
            'message': f'Курсор "{cursor.name}" применён!',
            'id': user_cursor.id,
            'css_code': user_cursor.css_code,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
@require_POST
def delete_cursor_style(request):
    """Delete a cursor style owned by the current user."""
    try:
        data = json.loads(request.body)
        cursor_id = data.get('cursor_id')

        if not cursor_id:
            return JsonResponse({'status': 'error', 'message': 'ID курсора не указан.'}, status=400)

        cursor = get_object_or_404(CursorStyle, id=cursor_id, user=request.user)
        cursor.delete()
        return JsonResponse({'status': 'ok', 'message': 'Курсор удалён!'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


# =============================================================================
# Public Mini-Games Gallery Endpoints
# =============================================================================

@login_required
def get_public_games(request):
    """Return all publicly shared mini-games from the community."""
    try:
        games = CustomMiniGame.objects.filter(is_public=True).select_related('user').order_by('-created_at')
        items = []
        for g in games:
            items.append({
                'id': g.id,
                'slot_number': g.slot_number,
                'title': g.title,
                'html_code': g.html_code,
                'css_code': g.css_code,
                'js_code': g.js_code,
                'creator': g.user.get_full_name() or g.user.username,
                'created_at': g.created_at.isoformat(),
            })
        return JsonResponse({'status': 'ok', 'count': len(items), 'games': items})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
@require_POST
def load_public_game(request):
    """Load a public community game into the editor for playing/editing."""
    try:
        data = json.loads(request.body)
        game_id = data.get('game_id')

        if not game_id:
            return JsonResponse({'status': 'error', 'message': 'ID игры не указан.'}, status=400)

        game = get_object_or_404(CustomMiniGame, id=game_id, is_public=True)
        return JsonResponse({
            'status': 'ok',
            'title': game.title,
            'html_code': game.html_code,
            'css_code': game.css_code,
            'js_code': game.js_code,
            'creator': game.user.get_full_name() or game.user.username,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


# =============================================================================
# Shop Purchase Endpoint
# =============================================================================

@login_required
@require_POST
def buy_shop_item(request):
    """Purchase a shop item with coins via AJAX. Deducts coins from user balance."""
    try:
        data = json.loads(request.body)
        item_id = data.get('item_id')

        if not item_id:
            return JsonResponse({'status': 'error', 'message': 'ID товара не указан.'}, status=400)

        item = get_object_or_404(ShopItem, id=item_id, is_active=True)
        user = request.user

        if user.coins < item.price:
            return JsonResponse({
                'status': 'error',
                'message': f'Недостаточно монеток! Нужно {item.price}, а у вас {user.coins}.',
                'coins': user.coins,
            }, status=400)

        # Deduct coins
        user.coins -= item.price
        user.save(update_fields=['coins'])

        return JsonResponse({
            'status': 'ok',
            'message': f'Товар "{item.name}" успешно куплен! Осталось {user.coins} монеток.',
            'coins': user.coins,
            'item_name': item.name,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


# =============================================================================
# Content Management Endpoints (Admin Panel)
# =============================================================================

@staff_member_required
def admin_list_materials(request):
    """Return all materials (UserDocument) for the admin content management tab."""
    try:
        materials = UserDocument.objects.all().order_by('-uploaded_at')
        items = []
        for m in materials:
            items.append({
                'id': m.id,
                'title': m.title,
                'file_url': m.file_url or '',
                'content_blocks': m.content_blocks or [],
                'uploaded_at': m.uploaded_at.isoformat(),
            })
        return JsonResponse({'status': 'ok', 'count': len(items), 'materials': items})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_create_material(request):
    """Create a new material (UserDocument) via AJAX."""
    try:
        data = json.loads(request.body)
        title = data.get('title', '').strip()
        if not title:
            return JsonResponse({'status': 'error', 'message': 'Название обязательно.'}, status=400)

        material = UserDocument.objects.create(
            title=title,
            file_url=data.get('file_url', '').strip() or None,
            content_blocks=data.get('content_blocks') or [],
        )
        return JsonResponse({
            'status': 'ok',
            'message': f'Материал "{title}" создан!',
            'id': material.id,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_update_material(request):
    """Update an existing material (UserDocument) via AJAX."""
    try:
        data = json.loads(request.body)
        material_id = data.get('material_id')
        if not material_id:
            return JsonResponse({'status': 'error', 'message': 'ID материала не указан.'}, status=400)

        material = get_object_or_404(UserDocument, id=material_id)
        title = data.get('title', '').strip()
        if not title:
            return JsonResponse({'status': 'error', 'message': 'Название обязательно.'}, status=400)

        material.title = title
        file_url = data.get('file_url', '').strip()
        material.file_url = file_url if file_url else None
        if 'content_blocks' in data:
            material.content_blocks = data['content_blocks']
        material.save()

        return JsonResponse({'status': 'ok', 'message': f'Материал "{title}" обновлён!'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_delete_material(request):
    """Delete a material (UserDocument) via AJAX."""
    try:
        data = json.loads(request.body)
        material_id = data.get('material_id')
        if not material_id:
            return JsonResponse({'status': 'error', 'message': 'ID материала не указан.'}, status=400)

        material = get_object_or_404(UserDocument, id=material_id)
        title = material.title
        material.delete()
        return JsonResponse({'status': 'ok', 'message': f'Материал "{title}" удалён!'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
def admin_list_homeworks(request):
    """Return all homeworks for the admin content management tab."""
    try:
        homeworks = Homework.objects.all().select_related('user').order_by('-created_at')
        items = []
        for hw in homeworks:
            items.append({
                'id': hw.id,
                'title': hw.title,
                'description': hw.description or '',
                'content_blocks': hw.content_blocks or [],
                'is_global': hw.is_global,
                'status': hw.status,
                'grade': hw.grade or '',
                'deadline': hw.deadline.isoformat() if hw.deadline else '',
                'user': hw.user.get_full_name() or hw.user.username,
                'created_at': hw.created_at.isoformat(),
            })
        return JsonResponse({'status': 'ok', 'count': len(items), 'homeworks': items})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_create_homework(request):
    """Create a new homework assignment via AJAX."""
    try:
        data = json.loads(request.body)
        title = data.get('title', '').strip()
        if not title:
            return JsonResponse({'status': 'error', 'message': 'Название обязательно.'}, status=400)

        # For global homeworks, assign to the admin user as the creator
        homework = Homework.objects.create(
            user=request.user,
            title=title,
            description=data.get('description', '').strip(),
            content_blocks=data.get('content_blocks') or [],
            is_global=data.get('is_global', False),
            status=data.get('status', 'process'),
            deadline=data.get('deadline') or None,
        )
        return JsonResponse({
            'status': 'ok',
            'message': f'Задание "{title}" создано!',
            'id': homework.id,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_update_homework(request):
    """Update an existing homework assignment via AJAX."""
    try:
        data = json.loads(request.body)
        homework_id = data.get('homework_id')
        if not homework_id:
            return JsonResponse({'status': 'error', 'message': 'ID задания не указан.'}, status=400)

        homework = get_object_or_404(Homework, id=homework_id)
        title = data.get('title', '').strip()
        if not title:
            return JsonResponse({'status': 'error', 'message': 'Название обязательно.'}, status=400)

        homework.title = title
        homework.description = data.get('description', '').strip()
        if 'content_blocks' in data:
            homework.content_blocks = data['content_blocks']
        homework.is_global = data.get('is_global', False)
        if 'status' in data:
            homework.status = data['status']
        if 'deadline' in data:
            homework.deadline = data['deadline'] or None
        homework.save()

        return JsonResponse({'status': 'ok', 'message': f'Задание "{title}" обновлено!'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_delete_homework(request):
    """Delete a homework assignment via AJAX."""
    try:
        data = json.loads(request.body)
        homework_id = data.get('homework_id')
        if not homework_id:
            return JsonResponse({'status': 'error', 'message': 'ID задания не указан.'}, status=400)

        homework = get_object_or_404(Homework, id=homework_id)
        title = homework.title
        homework.delete()
        return JsonResponse({'status': 'ok', 'message': f'Задание "{title}" удалено!'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


# =============================================================================
# Teacher Dashboard & Endpoints
# =============================================================================

def _is_teacher_or_admin(user):
    """Check if user is a teacher or admin."""
    return user.is_authenticated and (user.role in ('teacher', 'admin') or user.is_superuser)


@login_required
def teacher_dashboard_view(request):
    """Render the teacher dashboard with the teacher's single assigned class, students, attendance, Q&A, and homework."""
    if not _is_teacher_or_admin(request.user):
        return redirect('dashboard')

    user = request.user
    today = date.today()

    # Each teacher is bound to exactly one class via OneToOneField
    # Admins/superusers can also see their assigned class (if any)
    assigned_class = None
    if user.role == 'admin' or user.is_superuser:
        # Admins see all classes in a list for inspection, but still have a single "active" class concept
        # For simplicity, if admin has no taught_class, show the first class
        assigned_class = getattr(user, 'taught_class', None)
        if not assigned_class:
            assigned_class = SchoolClass.objects.first()
    else:
        # Teacher — get their single assigned class
        assigned_class = getattr(user, 'taught_class', None)

    # If no class assigned, pass empty state
    if assigned_class:
        students = list(assigned_class.students.all().values('id', 'username', 'first_name', 'last_name', 'xp', 'rank'))
        all_student_ids = {s['id'] for s in students}

        class_data = {
            'id': assigned_class.id,
            'name': assigned_class.name,
            'description': assigned_class.description or '',
            'teacher': assigned_class.teacher.get_full_name() if assigned_class.teacher else '—',
            'students': students,
            'student_count': len(students),
        }

        # Fetch attendance records for students in teacher's class (today)
        attendance_records = {}
        attendances = Attendance.objects.filter(
            user_id__in=all_student_ids,
            date=today
        ).select_related('user')
        for att in attendances:
            attendance_records[att.user_id] = {
                'id': att.id,
                'status': att.status,
                'session_name': att.session_name,
            }

        # Fetch Q&A questions from students in teacher's class
        questions = []
        qs = DiscussionQuestion.objects.filter(
            user_id__in=all_student_ids
        ).prefetch_related('answers', 'answers__user', 'user').order_by('-created_at')[:30]
        for q in qs:
            answers = []
            for a in q.answers.all():
                answers.append({
                    'id': a.id,
                    'content': a.content,
                    'is_official': a.is_official,
                    'user': a.user.get_full_name() or a.user.username,
                    'created_at': a.created_at.isoformat(),
                })
            questions.append({
                'id': q.id,
                'title': q.title,
                'content': q.content,
                'user': q.user.get_full_name() or q.user.username,
                'created_at': q.created_at.isoformat(),
                'answers': answers,
            })

        # Fetch homework submissions from students in teacher's class
        homeworks = []
        hws = Homework.objects.filter(
            user_id__in=all_student_ids
        ).select_related('user').order_by('-created_at')[:30]
        for hw in hws:
            homeworks.append({
                'id': hw.id,
                'title': hw.title,
                'status': hw.status,
                'grade': hw.grade or '',
                'user': hw.user.get_full_name() or hw.user.username,
                'submitted_at': hw.submitted_at.isoformat() if hw.submitted_at else '',
                'deadline': hw.deadline.isoformat() if hw.deadline else '',
                'created_at': hw.created_at.isoformat(),
            })
    else:
        # No class assigned — empty state
        class_data = None
        questions = []
        homeworks = []
        attendance_records = {}

    context = {
        'user': user,
        'class_data': json.dumps(class_data),
        'has_class': assigned_class is not None,
        'questions': json.dumps(questions),
        'homeworks': json.dumps(homeworks),
        'attendance_records': json.dumps(attendance_records),
        'today_str': today.isoformat(),
    }
    return render(request, 'teacher_dashboard.html', context)


@login_required
@require_POST
def teacher_mark_attendance(request):
    """Mark attendance for a student on a given date."""
    if not _is_teacher_or_admin(request.user):
        return JsonResponse({'status': 'error', 'message': 'Доступ запрещён.'}, status=403)

    try:
        data = json.loads(request.body)
        student_id = data.get('student_id')
        status = data.get('status', 'present')
        session_name = data.get('session_name', '').strip()
        att_date = data.get('date', date.today().isoformat())

        if status not in ('present', 'late', 'absent'):
            return JsonResponse({'status': 'error', 'message': 'Неверный статус.'}, status=400)

        student = get_object_or_404(User, id=student_id)

        # Check if teacher has access to this student
        if request.user.role != 'admin' and not request.user.is_superuser:
            teacher_class = getattr(request.user, 'taught_class', None)
            if not teacher_class or not teacher_class.students.filter(id=student.id).exists():
                return JsonResponse({'status': 'error', 'message': 'Студент не в вашем классе.'}, status=403)

        # Update or create attendance record
        attendance, created = Attendance.objects.update_or_create(
            user=student,
            date=att_date,
            defaults={'status': status, 'session_name': session_name}
        )

        return JsonResponse({
            'status': 'ok',
            'message': f'Посещаемость для {student.get_full_name() or student.username} обновлена.',
            'attendance_id': attendance.id,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
@require_POST
def teacher_answer_question(request):
    """Allow teacher to post an official answer to a student's question."""
    if not _is_teacher_or_admin(request.user):
        return JsonResponse({'status': 'error', 'message': 'Доступ запрещён.'}, status=403)

    try:
        data = json.loads(request.body)
        question_id = data.get('question_id')
        content = data.get('content', '').strip()

        if not content:
            return JsonResponse({'status': 'error', 'message': 'Ответ не может быть пустым.'}, status=400)

        question = get_object_or_404(DiscussionQuestion, id=question_id)

        # Check if teacher has access to this question's student
        if request.user.role != 'admin' and not request.user.is_superuser:
            teacher_class = getattr(request.user, 'taught_class', None)
            if not teacher_class or not teacher_class.students.filter(id=question.user.id).exists():
                return JsonResponse({'status': 'error', 'message': 'Вопрос не из вашего класса.'}, status=403)

        answer = DiscussionAnswer.objects.create(
            question=question,
            user=request.user,
            content=content,
            is_official=True,
        )

        return JsonResponse({
            'status': 'ok',
            'message': 'Ответ опубликован!',
            'answer_id': answer.id,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
def teacher_get_attendance(request):
    """Return attendance records for a specific class and date."""
    if not _is_teacher_or_admin(request.user):
        return JsonResponse({'status': 'error', 'message': 'Доступ запрещён.'}, status=403)

    try:
        class_id = request.GET.get('class_id')
        att_date = request.GET.get('date', date.today().isoformat())

        school_class = get_object_or_404(SchoolClass, id=class_id)

        # Check teacher access
        if request.user.role != 'admin' and not request.user.is_superuser:
            teacher_class = getattr(request.user, 'taught_class', None)
            if not teacher_class or teacher_class.id != school_class.id:
                return JsonResponse({'status': 'error', 'message': 'Доступ запрещён.'}, status=403)

        students = school_class.students.all().prefetch_related('attendances')
        records = {}
        for student in students:
            att = Attendance.objects.filter(user=student, date=att_date).first()
            records[student.id] = {
                'id': att.id if att else None,
                'status': att.status if att else '',
                'session_name': att.session_name if att else '',
                'name': student.get_full_name() or student.username,
            }

        return JsonResponse({'status': 'ok', 'records': records})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


# =============================================================================
# Admin Panel — Users & Classes Management Endpoints
# =============================================================================

@staff_member_required
@require_POST
def admin_create_user(request):
    """Create a new user (student or teacher) via AJAX."""
    try:
        data = json.loads(request.body)
        username = data.get('username', '').strip()
        full_name = data.get('full_name', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '')
        role = data.get('role', 'student')

        if not username or not password:
            return JsonResponse({'status': 'error', 'message': 'Логин и пароль обязательны.'}, status=400)

        if User.objects.filter(username=username).exists():
            return JsonResponse({'status': 'error', 'message': 'Пользователь с таким логином уже существует.'}, status=400)

        first_name = ''
        last_name = ''
        if full_name:
            parts = full_name.split(maxsplit=1)
            first_name = parts[0]
            last_name = parts[1] if len(parts) > 1 else ''

        user = User.objects.create_user(
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
            password=password,
            role=role,
        )

        return JsonResponse({
            'status': 'ok',
            'message': f'Пользователь "{username}" создан!',
            'id': user.id,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_delete_user(request):
    """Delete a user via AJAX."""
    try:
        data = json.loads(request.body)
        user_id = data.get('user_id')
        user = get_object_or_404(User, id=user_id)

        # Prevent self-deletion
        if user.id == request.user.id:
            return JsonResponse({'status': 'error', 'message': 'Нельзя удалить себя.'}, status=400)

        username = user.username
        user.delete()
        return JsonResponse({'status': 'ok', 'message': f'Пользователь "{username}" удалён.'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
def admin_list_users(request):
    """Return all users for the Users & Classes management tab."""
    try:
        users = User.objects.all().order_by('-date_joined')
        items = []
        for u in users:
            items.append({
                'id': u.id,
                'username': u.username,
                'full_name': u.get_full_name() or u.username,
                'email': u.email,
                'role': u.role,
                'is_active': u.is_active,
                'is_staff': u.is_staff,
                'date_joined': u.date_joined.isoformat(),
            })
        return JsonResponse({'status': 'ok', 'count': len(items), 'users': items})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_create_class(request):
    """Create a new SchoolClass via AJAX. If a teacher is assigned and already has a class, reassign them cleanly."""
    try:
        data = json.loads(request.body)
        name = data.get('name', '').strip()
        if not name:
            return JsonResponse({'status': 'error', 'message': 'Название класса обязательно.'}, status=400)

        teacher_id = data.get('teacher_id')
        teacher = None
        if teacher_id:
            teacher = get_object_or_404(User, id=teacher_id)
            # Enforce single-class-per-teacher: if teacher already has a class, clear it
            try:
                old_class = teacher.taught_class
                if old_class:
                    old_class.teacher = None
                    old_class.save(update_fields=['teacher'])
            except SchoolClass.DoesNotExist:
                pass

        school_class = SchoolClass.objects.create(
            name=name,
            teacher=teacher,
            description=data.get('description', '').strip(),
        )

        # Add students
        student_ids = data.get('student_ids', [])
        for sid in student_ids:
            student = User.objects.filter(id=sid, role='student').first()
            if student:
                school_class.students.add(student)

        return JsonResponse({
            'status': 'ok',
            'message': f'Класс "{name}" создан!',
            'id': school_class.id,
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_update_class(request):
    """Update a SchoolClass (change teacher, add/remove students). Enforces single-class-per-teacher."""
    try:
        data = json.loads(request.body)
        class_id = data.get('class_id')
        school_class = get_object_or_404(SchoolClass, id=class_id)

        name = data.get('name', '').strip()
        if name:
            school_class.name = name

        description = data.get('description', '').strip()
        school_class.description = description

        teacher_id = data.get('teacher_id')
        if teacher_id:
            new_teacher = get_object_or_404(User, id=teacher_id)
            # Enforce single-class-per-teacher: if teacher already has another class, clear it
            try:
                old_class = new_teacher.taught_class
                if old_class and old_class.id != class_id:
                    old_class.teacher = None
                    old_class.save(update_fields=['teacher'])
            except SchoolClass.DoesNotExist:
                pass
            school_class.teacher = new_teacher
        else:
            school_class.teacher = None

        school_class.save()

        # Update students
        if 'student_ids' in data:
            school_class.students.set([])
            for sid in data['student_ids']:
                student = User.objects.filter(id=sid, role='student').first()
                if student:
                    school_class.students.add(student)

        return JsonResponse({'status': 'ok', 'message': f'Класс "{school_class.name}" обновлён!'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
@require_POST
def admin_delete_class(request):
    """Delete a SchoolClass via AJAX."""
    try:
        data = json.loads(request.body)
        class_id = data.get('class_id')
        school_class = get_object_or_404(SchoolClass, id=class_id)
        name = school_class.name
        school_class.delete()
        return JsonResponse({'status': 'ok', 'message': f'Класс "{name}" удалён.'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@staff_member_required
def admin_list_classes(request):
    """Return all SchoolClasses for the Users & Classes management tab."""
    try:
        classes = SchoolClass.objects.all().prefetch_related('students', 'teacher')
        items = []
        for cls in classes:
            students = list(cls.students.all().values('id', 'username', 'first_name', 'last_name'))
            items.append({
                'id': cls.id,
                'name': cls.name,
                'description': cls.description or '',
                'teacher_id': cls.teacher.id if cls.teacher else None,
                'teacher_name': cls.teacher.get_full_name() if cls.teacher else '—',
                'students': students,
                'student_count': len(students),
                'created_at': cls.created_at.isoformat(),
            })
        return JsonResponse({'status': 'ok', 'count': len(items), 'classes': items})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


# =============================================================================
# Teacher Homework Management Endpoints
# =============================================================================

@login_required
@require_POST
def teacher_create_homework(request):
    """Allow teacher to create a homework assignment for their class(es)."""
    if not _is_teacher_or_admin(request.user):
        return JsonResponse({'status': 'error', 'message': 'Доступ запрещён.'}, status=403)

    try:
        data = json.loads(request.body)
        title = data.get('title', '').strip()
        if not title:
            return JsonResponse({'status': 'error', 'message': 'Название обязательно.'}, status=400)

        deadline_str = data.get('deadline', '').strip()
        deadline = None
        if deadline_str:
            try:
                deadline = datetime.strptime(deadline_str, '%Y-%m-%dT%H:%M')
            except ValueError:
                return JsonResponse({'status': 'error', 'message': 'Неверный формат дедлайна.'}, status=400)

        content_blocks = data.get('content_blocks', [])
        class_id = data.get('class_id')

        # If targeting a specific class, create homework for each student
        if class_id:
            school_class = get_object_or_404(SchoolClass, id=class_id)
            # Check teacher access
            if request.user.role != 'admin' and not request.user.is_superuser:
                teacher_class = getattr(request.user, 'taught_class', None)
                if not teacher_class or teacher_class.id != school_class.id:
                    return JsonResponse({'status': 'error', 'message': 'Это не ваш класс.'}, status=403)

            students = school_class.students.all()
            created_count = 0
            for student in students:
                Homework.objects.create(
                    user=student,
                    title=title,
                    description=data.get('description', '').strip(),
                    content_blocks=content_blocks,
                    deadline=deadline,
                    status='process',
                )
                created_count += 1

            return JsonResponse({
                'status': 'ok',
                'message': f'Задание "{title}" создано для {created_count} студентов!',
            })
        else:
            # Create a global homework (no specific class)
            Homework.objects.create(
                user=request.user,  # teacher as owner for global homework
                title=title,
                description=data.get('description', '').strip(),
                content_blocks=content_blocks,
                deadline=deadline,
                status='process',
                is_global=True,
            )
            return JsonResponse({
                'status': 'ok',
                'message': f'Глобальное задание "{title}" создано!',
            })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
@require_POST
def teacher_delete_homework(request):
    """Allow teacher to delete homework they created for their classes."""
    if not _is_teacher_or_admin(request.user):
        return JsonResponse({'status': 'error', 'message': 'Доступ запрещён.'}, status=403)

    try:
        data = json.loads(request.body)
        homework_id = data.get('homework_id')
        homework = get_object_or_404(Homework, id=homework_id)

        # Check if teacher has access to this homework's student
        if request.user.role != 'admin' and not request.user.is_superuser:
            teacher_class = getattr(request.user, 'taught_class', None)
            if not teacher_class or not teacher_class.students.filter(id=homework.user.id).exists():
                return JsonResponse({'status': 'error', 'message': 'Задание не из вашего класса.'}, status=403)

        title = homework.title
        homework.delete()
        return JsonResponse({'status': 'ok', 'message': f'Задание "{title}" удалено.'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
def teacher_list_homeworks(request):
    """Return all homework assignments for students in teacher's classes, grouped by assignment."""
    if not _is_teacher_or_admin(request.user):
        return JsonResponse({'status': 'error', 'message': 'Доступ запрещён.'}, status=403)

    try:
        # Get all student IDs in teacher's classes
        if request.user.role == 'admin' or request.user.is_superuser:
            classes = SchoolClass.objects.all()
        else:
            teacher_class = getattr(request.user, 'taught_class', None)
            classes = [teacher_class] if teacher_class else []

        all_student_ids = set()
        for cls in classes:
            all_student_ids.update(cls.students.values_list('id', flat=True))

        homeworks = []
        if all_student_ids:
            hws = Homework.objects.filter(
                user_id__in=all_student_ids
            ).select_related('user').order_by('-created_at')[:50]
            for hw in hws:
                homeworks.append({
                    'id': hw.id,
                    'title': hw.title,
                    'status': hw.status,
                    'grade': hw.grade or '',
                    'user_id': hw.user.id,
                    'user': hw.user.get_full_name() or hw.user.username,
                    'submitted_at': hw.submitted_at.isoformat() if hw.submitted_at else '',
                    'deadline': hw.deadline.isoformat() if hw.deadline else '',
                    'created_at': hw.created_at.isoformat(),
                    'content_blocks': hw.content_blocks or [],
                })

        return JsonResponse({'status': 'ok', 'homeworks': homeworks})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


# =============================================================================
# Guest Mode
# =============================================================================

def guest_login(request):
    """Login as a guest without an account — sets session flag and redirects to dashboard."""
    request.session['is_guest'] = True
    return redirect('dashboard')


def render_guest_dashboard(request):
    """Render the student dashboard for a guest user with placeholder data."""
    # Create a fake user-like object for template rendering
    class GuestUser:
        username = 'Гость'
        first_name = ''
        last_name = ''
        email = ''
        xp = 0
        rank = 'Гость'
        max_xp = 1000
        coins = 0
        streak_days = 0
        role = 'guest'
        is_authenticated = False
        is_superuser = False
        is_staff = False
        is_active = True

        def get_full_name(self):
            return 'Гость'

        def get_xp_percentage(self):
            return 0

        def get_next_rank_name(self):
            return '—'

    guest = GuestUser()

    context = {
        'user': guest,
        'is_guest': True,
        'test_view': '',
        'user_xp': 0,
        'user_rank': 'Гость',
        'user_max_xp': 1000,
        'xp_percentage': 0,
        'next_rank_name': '—',
        'total_sessions': 0,
        'present_count': 0,
        'late_count': 0,
        'absent_count': 0,
        'present_pct': 0,
        'late_pct': 0,
        'absent_pct': 0,
        'attendance_rate': 0,
        'grades': [],
        'total_grades': 0,
        'grade_5_count': 0,
        'grade_4_count': 0,
        'grade_3_count': 0,
        'grade_2_count': 0,
        'grade_5_pct': 0,
        'grade_4_pct': 0,
        'grade_3_pct': 0,
        'grade_2_pct': 0,
        'chart_columns': [],
        'stream_ranking_others': [],
        'group_ranking_others': [],
        'homework_checking': [],
        'homework_graded': [],
        'homework_process': [],
        'homework_checking_count': 0,
        'homework_graded_count': 0,
        'homework_process_count': 0,
        'project_initiatives': ProjectInitiative.objects.all().prefetch_related('sections')[:5],
        'user_joined_initiative_ids': [],
        'feedbacks': Feedback.objects.all()[:10],
        'questions': DiscussionQuestion.objects.prefetch_related('answers', 'answers__user', 'user')[:10],
        'shop_items': ShopItem.objects.filter(is_active=True),
        'materials': UserDocument.objects.all().order_by('-uploaded_at')[:10],
    }
    return render(request, 'dashboard.html', context)


# =============================================================================
# Test View Endpoints
# =============================================================================

@login_required
def test_view_student(request):
    """Allow admin/teacher to view the student dashboard in test mode."""
    if not (request.user.is_authenticated and (request.user.is_superuser or request.user.role in ('admin', 'teacher'))):
        return redirect('dashboard')
    # Redirect to dashboard with test_view query parameter
    return redirect('%s?test_view=student' % reverse('dashboard'))


@login_required
def test_view_teacher(request):
    """Allow admin to view the teacher dashboard in test mode."""
    if not (request.user.is_authenticated and (request.user.is_superuser or request.user.role == 'admin')):
        return redirect('dashboard')
    # Set session flag and redirect
    request.session['test_view_teacher'] = True
    return redirect('teacher_dashboard')


# =============================================================================
# Chat Endpoints
# =============================================================================

@login_required
@require_POST
def chat_send_message(request):
    """Send a chat message via AJAX."""
    try:
        data = json.loads(request.body)
        room = data.get('room', 'support')
        message_text = data.get('message_text', '').strip()
        recipient_id = data.get('recipient_id')

        if not message_text:
            return JsonResponse({'status': 'error', 'message': 'Сообщение не может быть пустым.'}, status=400)

        # Validate room type
        if room not in ('support', 'teacher'):
            return JsonResponse({'status': 'error', 'message': 'Неверный тип комнаты.'}, status=400)

        # Determine recipient based on room type and explicit recipient_id
        recipient = None

        # If recipient_id is explicitly provided, use it (for replies)
        if recipient_id:
            recipient = User.objects.filter(id=recipient_id).first()
        elif request.user.role == 'student':
            # Student sending to a room — auto-resolve recipient
            if room == 'teacher':
                # Message to teacher — find the student's class teacher
                classes = getattr(request.user, 'classes', None)
                if classes:
                    teacher = classes.first().teacher if classes.first() else None
                    if teacher:
                        recipient = teacher
            # For support room, recipient stays None (broadcast to all admins)
        elif request.user.role in ('admin', 'teacher') or request.user.is_superuser:
            # Admin/teacher sending — if no explicit recipient, it's a broadcast
            pass

        msg = ChatMessage.objects.create(
            sender=request.user,
            recipient=recipient,
            room=room,
            message_text=message_text,
        )

        return JsonResponse({
            'status': 'ok',
            'message_id': msg.id,
            'timestamp': msg.timestamp.isoformat(),
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
def chat_load_messages(request):
    """Load chat messages for a specific room."""
    try:
        room = request.GET.get('room', 'support')
        try:
            limit = int(request.GET.get('limit', 50))
        except (ValueError, TypeError):
            limit = 50

        # Validate room type
        if room not in ('support', 'teacher'):
            room = 'support'

        user_role = getattr(request.user, 'role', None) or ''
        is_admin_or_teacher = request.user.is_superuser or user_role in ('admin', 'teacher')

        if is_admin_or_teacher:
            # Admin/teacher/superuser sees all messages in the room
            if user_role == 'teacher':
                teacher_class = getattr(request.user, 'taught_class', None)
                if teacher_class and room == 'teacher':
                    student_ids = list(teacher_class.students.values_list('id', flat=True))
                    qs = ChatMessage.objects.filter(
                        Q(sender_id__in=student_ids, room=room) |
                        Q(sender=request.user, room=room) |
                        Q(recipient=request.user, room=room)
                    ).select_related('sender', 'recipient').order_by('timestamp')
                else:
                    # Teacher in support room or without a class — see student messages
                    # AND their own sent/received messages
                    qs = ChatMessage.objects.filter(
                        Q(room=room, sender__role='student') |
                        Q(sender=request.user, room=room) |
                        Q(recipient=request.user, room=room)
                    ).select_related('sender', 'recipient').order_by('timestamp')
            else:
                # Admin sees all messages in the room
                qs = ChatMessage.objects.filter(
                    room=room
                ).select_related('sender', 'recipient').order_by('timestamp')

            # Mark messages as read (before slicing)
            qs.filter(recipient=request.user, is_read=False).update(is_read=True)
            messages = qs[:limit]
        else:
            # Student sees messages they sent and messages from staff/teachers
            messages = ChatMessage.objects.filter(
                Q(sender=request.user, room=room) |
                Q(recipient=request.user, room=room) |
                Q(room=room, sender__role__in=('admin', 'teacher'), recipient__isnull=True)
            ).select_related('sender', 'recipient').order_by('timestamp')[:limit]

        items = []
        for msg in messages:
            items.append({
                'id': msg.id,
                'sender': msg.sender.get_full_name() or msg.sender.username,
                'sender_id': msg.sender.id,
                'sender_role': msg.sender.role,
                'message_text': msg.message_text,
                'timestamp': msg.timestamp.isoformat(),
                'is_mine': msg.sender.id == request.user.id,
                'is_read': msg.is_read,
                'recipient_id': msg.recipient.id if msg.recipient else None,
            })

        return JsonResponse({'status': 'ok', 'messages': items})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
@require_POST
def chat_delete_message(request, message_id):
    """Allow admin/superuser to delete a chat message."""
    try:
        if not (request.user.is_authenticated and (request.user.is_superuser or request.user.is_staff)):
            return JsonResponse({'status': 'error', 'message': 'Доступ запрещён.'}, status=403)

        msg = ChatMessage.objects.filter(id=message_id).first()
        if not msg:
            return JsonResponse({'status': 'error', 'message': 'Сообщение не найдено.'}, status=404)

        msg.delete()
        return JsonResponse({'status': 'ok', 'message': 'Сообщение удалено.'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
def chat_unread_count(request):
    """Return unread message count for the current user."""
    try:
        if request.user.role == 'student':
            count = ChatMessage.objects.filter(
                recipient=request.user,
                is_read=False
            ).count()
        elif request.user.role in ('admin', 'teacher') or request.user.is_superuser:
            # Count unread messages sent by students to this user
            count = ChatMessage.objects.filter(
                recipient=request.user,
                is_read=False
            ).count()
        else:
            count = 0

        return JsonResponse({'status': 'ok', 'unread_count': count})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
@require_POST
def chat_reply_message(request):
    """Allow admin/teacher to reply to a student's chat message."""
    try:
        if not (request.user.is_authenticated and (request.user.is_superuser or request.user.role in ('admin', 'teacher'))):
            return JsonResponse({'status': 'error', 'message': 'Доступ запрещён.'}, status=403)

        data = json.loads(request.body)
        room = data.get('room', 'support')
        message_text = data.get('message_text', '').strip()
        recipient_id = data.get('recipient_id')

        if not message_text:
            return JsonResponse({'status': 'error', 'message': 'Сообщение не может быть пустым.'}, status=400)

        # Validate room type
        if room not in ('support', 'teacher'):
            return JsonResponse({'status': 'error', 'message': 'Неверный тип комнаты.'}, status=400)

        recipient = None
        if recipient_id:
            recipient = User.objects.filter(id=recipient_id).first()

        msg = ChatMessage.objects.create(
            sender=request.user,
            recipient=recipient,
            room=room,
            message_text=message_text,
        )

        return JsonResponse({
            'status': 'ok',
            'message_id': msg.id,
            'timestamp': msg.timestamp.isoformat(),
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)