"""
URL configuration for App project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from home import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.landing_page, name='landing'),
    path('main/', views.main, name='main'),
    path('register/', views.register, name='register'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('admin-panel/', views.admin_panel_view, name='admin_panel'),
    # Admin panel AJAX endpoints
    path('admin-panel/update-user/', views.admin_update_user, name='admin_update_user'),
    path('admin-panel/update-attendance/', views.admin_update_attendance, name='admin_update_attendance'),
    path('admin-panel/delete-attendance/', views.admin_delete_attendance, name='admin_delete_attendance'),
    path('admin-panel/update-grade/', views.admin_update_grade, name='admin_update_grade'),
    path('admin-panel/delete-grade/', views.admin_delete_grade, name='admin_delete_grade'),
    path('admin-panel/user/<int:user_id>/', views.admin_user_detail, name='admin_user_detail'),
    # Custom mini-game save/load endpoints
    path('save-custom-game/', views.save_custom_game, name='save_custom_game'),
    path('load-custom-games/', views.load_custom_games, name='load_custom_games'),
    path('load-custom-game-slot/', views.load_custom_game_slot, name='load_custom_game_slot'),
    # Feedback endpoints
    path('submit-feedback/', views.submit_feedback, name='submit_feedback'),
    path('get-feedback-replies/', views.get_feedback_replies, name='get_feedback_replies'),
    # Project initiative endpoints
    path('join-project/', views.join_project_initiative, name='join_project_initiative'),
    path('create-project/', views.create_project_initiative, name='create_project_initiative'),
    # Support chat
    path('support-chat/', views.support_chat_view, name='support_chat'),
    # Calendar events API
    path('calendar-events/', views.calendar_events, name='calendar_events'),
    path('api/calendar/add/', views.add_calendar_task, name='add_calendar_task'),
    path('api/qa/ask/', views.ask_question, name='ask_question'),
    path('api/qa/answer/', views.answer_question, name='answer_question'),
    # Admin feedback endpoints
    path('admin-panel/get-feedback/', views.admin_get_all_feedback, name='admin_get_all_feedback'),
    path('admin-panel/reply-feedback/', views.admin_reply_to_feedback, name='admin_reply_to_feedback'),
    # Cursor style endpoints
    path('save-cursor-style/', views.save_cursor_style, name='save_cursor_style'),
    path('my-cursor-styles/', views.get_my_cursor_styles, name='get_my_cursor_styles'),
    path('public-cursor-styles/', views.get_public_cursor_styles, name='get_public_cursor_styles'),
    path('apply-cursor-style/', views.apply_cursor_style, name='apply_cursor_style'),
    path('delete-cursor-style/', views.delete_cursor_style, name='delete_cursor_style'),
    # Public mini-games gallery endpoints
    path('public-games/', views.get_public_games, name='get_public_games'),
    path('load-public-game/', views.load_public_game, name='load_public_game'),
    # Shop endpoints
    path('buy-shop-item/', views.buy_shop_item, name='buy_shop_item'),
    # Content Management endpoints (Admin Panel)
    path('admin-panel/list-materials/', views.admin_list_materials, name='admin_list_materials'),
    path('admin-panel/create-material/', views.admin_create_material, name='admin_create_material'),
    path('admin-panel/update-material/', views.admin_update_material, name='admin_update_material'),
    path('admin-panel/delete-material/', views.admin_delete_material, name='admin_delete_material'),
    path('admin-panel/list-homeworks/', views.admin_list_homeworks, name='admin_list_homeworks'),
    path('admin-panel/create-homework/', views.admin_create_homework, name='admin_create_homework'),
    path('admin-panel/update-homework/', views.admin_update_homework, name='admin_update_homework'),
    path('admin-panel/delete-homework/', views.admin_delete_homework, name='admin_delete_homework'),
    # Teacher Dashboard
    path('teacher/dashboard/', views.teacher_dashboard_view, name='teacher_dashboard'),
    path('teacher/mark-attendance/', views.teacher_mark_attendance, name='teacher_mark_attendance'),
    path('teacher/answer-question/', views.teacher_answer_question, name='teacher_answer_question'),
    path('teacher/attendance/', views.teacher_get_attendance, name='teacher_get_attendance'),
    path('teacher/homeworks/', views.teacher_list_homeworks, name='teacher_list_homeworks'),
    path('teacher/create-homework/', views.teacher_create_homework, name='teacher_create_homework'),
    path('teacher/delete-homework/', views.teacher_delete_homework, name='teacher_delete_homework'),
    # Admin Panel — Users & Classes Management
    path('admin-panel/list-users/', views.admin_list_users, name='admin_list_users'),
    path('admin-panel/create-user/', views.admin_create_user, name='admin_create_user'),
    path('admin-panel/delete-user/', views.admin_delete_user, name='admin_delete_user'),
    path('admin-panel/list-classes/', views.admin_list_classes, name='admin_list_classes'),
    path('admin-panel/create-class/', views.admin_create_class, name='admin_create_class'),
    path('admin-panel/update-class/', views.admin_update_class, name='admin_update_class'),
    path('admin-panel/delete-class/', views.admin_delete_class, name='admin_delete_class'),
    # Guest Mode
    path('guest-login/', views.guest_login, name='guest_login'),
    # Test View
    path('test-view/student/', views.test_view_student, name='test_view_student'),
    path('test-view/teacher/', views.test_view_teacher, name='test_view_teacher'),
    # Chat Endpoints
    path('chat/send/', views.chat_send_message, name='chat_send_message'),
    path('chat/load/', views.chat_load_messages, name='chat_load_messages'),
    path('chat/unread/', views.chat_unread_count, name='chat_unread_count'),
    path('chat/reply/', views.chat_reply_message, name='chat_reply_message'),
    path('chat/delete/<int:message_id>/', views.chat_delete_message, name='chat_delete_message'),
]

# Serve static and media files during local development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
