import json
from django.test import TestCase, Client
from django.contrib.auth import get_user_model
from .models import User, SchoolClass, ChatMessage

UserModel = get_user_model()


class ChatEndpointTests(TestCase):
    """Test chat endpoints for student, teacher, and admin roles."""

    def setUp(self):
        self.client = Client()
        # Create users
        self.student = User.objects.create_user(
            username='student1', password='pass123',
            first_name='Ivan', last_name='Petrov',
            role='student', email='student@test.com'
        )
        self.teacher = User.objects.create_user(
            username='teacher1', password='pass123',
            first_name='Anna', last_name='Sidorova',
            role='teacher', email='teacher@test.com'
        )
        self.admin = User.objects.create_user(
            username='admin1', password='pass123',
            first_name='Admin', last_name='User',
            role='admin', email='admin@test.com', is_staff=True, is_superuser=True
        )
        # Create a class with the teacher and student
        self.school_class = SchoolClass.objects.create(
            name='Python 101',
            teacher=self.teacher,
            description='Intro to Python'
        )
        self.school_class.students.add(self.student)

    # ---- chat_load_messages tests ----

    def test_chat_load_as_student_support(self):
        """Student can load support room messages."""
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=50')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        self.assertIn('messages', data)

    def test_chat_load_as_student_teacher(self):
        """Student can load teacher room messages."""
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        self.assertIn('messages', data)

    def test_chat_load_as_teacher_support(self):
        """Teacher can load support room messages."""
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=50')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')

    def test_chat_load_as_teacher_teacher(self):
        """Teacher can load teacher room messages."""
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')

    def test_chat_load_as_admin_support(self):
        """Admin can load support room messages."""
        self.client.login(username='admin1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=50')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')

    def test_chat_load_as_admin_teacher(self):
        """Admin can load teacher room messages."""
        self.client.login(username='admin1', password='pass123')
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')

    def test_chat_load_invalid_limit(self):
        """Invalid limit parameter should not cause 400."""
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=abc')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')

    def test_chat_load_unauthenticated(self):
        """Unauthenticated user should be redirected to login."""
        resp = self.client.get('/chat/load/?room=support&limit=50')
        self.assertEqual(resp.status_code, 302)  # Redirect to login

    # ---- chat_send_message tests ----

    def test_chat_send_as_student_support(self):
        """Student can send a message to support room."""
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'support', 'message_text': 'Hello support!'}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        self.assertEqual(ChatMessage.objects.count(), 1)
        msg = ChatMessage.objects.first()
        self.assertEqual(msg.sender, self.student)
        self.assertEqual(msg.room, 'support')
        self.assertEqual(msg.message_text, 'Hello support!')

    def test_chat_send_as_student_teacher(self):
        """Student can send a message to teacher room."""
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Hello teacher!'}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        msg = ChatMessage.objects.first()
        self.assertEqual(msg.recipient, self.teacher)

    def test_chat_send_as_teacher_with_recipient(self):
        """Teacher can send a reply to a specific student."""
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({
                'room': 'teacher',
                'message_text': 'Great job!',
                'recipient_id': self.student.id,
            }),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        msg = ChatMessage.objects.first()
        self.assertEqual(msg.sender, self.teacher)
        self.assertEqual(msg.recipient, self.student)

    def test_chat_send_as_admin_with_recipient(self):
        """Admin can send a reply to a specific student."""
        self.client.login(username='admin1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({
                'room': 'support',
                'message_text': 'We will help you!',
                'recipient_id': self.student.id,
            }),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        msg = ChatMessage.objects.first()
        self.assertEqual(msg.sender, self.admin)
        self.assertEqual(msg.recipient, self.student)

    def test_chat_send_empty_message(self):
        """Empty message should return 400."""
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'support', 'message_text': '   '}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 400)
        data = resp.json()
        self.assertEqual(data['status'], 'error')

    def test_chat_send_invalid_room(self):
        """Invalid room should return 400."""
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'invalid', 'message_text': 'test'}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 400)
        data = resp.json()
        self.assertEqual(data['status'], 'error')

    # ---- Two-way message delivery tests ----

    def test_two_way_student_admin(self):
        """Student sends to support, admin sees it and replies, student sees reply."""
        # Student sends message
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'support', 'message_text': 'Help needed!'}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)

        # Admin loads messages and sees student's message
        self.client.login(username='admin1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=50')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(len(data['messages']), 1)
        self.assertEqual(data['messages'][0]['message_text'], 'Help needed!')
        self.assertEqual(data['messages'][0]['sender_role'], 'student')

        # Admin replies
        resp = self.client.post('/chat/send/',
            data=json.dumps({
                'room': 'support',
                'message_text': 'We will help!',
                'recipient_id': self.student.id,
            }),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)

        # Student loads messages and sees admin's reply
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=50')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(len(data['messages']), 2)
        self.assertEqual(data['messages'][1]['message_text'], 'We will help!')
        self.assertEqual(data['messages'][1]['sender_role'], 'admin')

    def test_two_way_student_teacher(self):
        """Student sends to teacher, teacher sees it and replies, student sees reply."""
        # Student sends message
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Question about homework'}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)

        # Teacher loads messages and sees student's message
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(len(data['messages']), 1)
        self.assertEqual(data['messages'][0]['message_text'], 'Question about homework')

        # Teacher replies
        resp = self.client.post('/chat/send/',
            data=json.dumps({
                'room': 'teacher',
                'message_text': 'Check the documentation',
                'recipient_id': self.student.id,
            }),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)

        # Student loads messages and sees teacher's reply
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(len(data['messages']), 2)
        self.assertEqual(data['messages'][1]['message_text'], 'Check the documentation')
        self.assertEqual(data['messages'][1]['sender_role'], 'teacher')

    # ---- chat_reply_message tests ----

    def test_chat_reply_as_admin(self):
        """Admin can use chat_reply endpoint."""
        self.client.login(username='admin1', password='pass123')
        resp = self.client.post('/chat/reply/',
            data=json.dumps({
                'room': 'support',
                'message_text': 'Reply from admin',
                'recipient_id': self.student.id,
            }),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')

    def test_chat_reply_as_teacher(self):
        """Teacher can use chat_reply endpoint."""
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.post('/chat/reply/',
            data=json.dumps({
                'room': 'teacher',
                'message_text': 'Reply from teacher',
                'recipient_id': self.student.id,
            }),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')

    def test_chat_reply_as_student_denied(self):
        """Student cannot use chat_reply endpoint (403)."""
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/reply/',
            data=json.dumps({
                'room': 'support',
                'message_text': 'Reply from student',
            }),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 403)

    # ---- chat_unread_count tests ----

    def test_chat_unread_count_student(self):
        """Student can get unread count."""
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/chat/unread/')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        self.assertIn('unread_count', data)

    def test_chat_unread_count_admin(self):
        """Admin can get unread count."""
        self.client.login(username='admin1', password='pass123')
        resp = self.client.get('/chat/unread/')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')

    # ---- Test View (impersonation) tests ----

    def test_test_view_student_redirect(self):
        """Admin clicking 'View as Student' should redirect (302), not 500."""
        self.client.login(username='admin1', password='pass123')
        resp = self.client.get('/test-view/student/')
        self.assertEqual(resp.status_code, 302)
        # Should redirect to dashboard with test_view=student query param
        self.assertIn('/dashboard', resp.url)
        self.assertIn('test_view=student', resp.url)

    def test_test_view_student_as_teacher(self):
        """Teacher clicking 'View as Student' should redirect (302), not 500."""
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.get('/test-view/student/')
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/dashboard', resp.url)

    def test_test_view_student_as_student_denied(self):
        """Student cannot access test-view/student (redirects to dashboard)."""
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/test-view/student/')
        self.assertEqual(resp.status_code, 302)

    def test_test_view_teacher_redirect(self):
        """Admin clicking 'View as Teacher' should redirect (302)."""
        self.client.login(username='admin1', password='pass123')
        resp = self.client.get('/test-view/teacher/')
        self.assertEqual(resp.status_code, 302)
        self.assertIn('teacher', resp.url)

    def test_test_view_student_follow_redirect(self):
        """Admin clicking 'View as Student' should eventually render dashboard (200 OK)."""
        self.client.login(username='admin1', password='pass123')
        resp = self.client.get('/test-view/student/', follow=True)
        self.assertEqual(resp.status_code, 200)

    def test_test_view_teacher_follow_redirect(self):
        """Admin clicking 'View as Teacher' should eventually render teacher dashboard (200 OK)."""
        self.client.login(username='admin1', password='pass123')
        resp = self.client.get('/test-view/teacher/', follow=True)
        self.assertEqual(resp.status_code, 200)

    # ---- Chat room separation tests ----

    def test_chat_rooms_are_separate(self):
        """Messages in support room should not appear in teacher room and vice versa."""
        # Student sends to support
        self.client.login(username='student1', password='pass123')
        self.client.post('/chat/send/',
            data=json.dumps({'room': 'support', 'message_text': 'Support question'}),
            content_type='application/json'
        )
        # Student sends to teacher
        self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Teacher question'}),
            content_type='application/json'
        )

        # Admin loads support room — should only see support message
        self.client.login(username='admin1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        support_texts = [m['message_text'] for m in data['messages']]
        self.assertIn('Support question', support_texts)
        self.assertNotIn('Teacher question', support_texts)

        # Admin loads teacher room — should only see teacher message
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        teacher_texts = [m['message_text'] for m in data['messages']]
        self.assertIn('Teacher question', teacher_texts)
        self.assertNotIn('Support question', teacher_texts)

    def test_chat_load_as_superuser_empty_role(self):
        """Superuser with empty role should still see all messages (not treated as student)."""
        # Create a superuser with empty role
        superuser = User.objects.create_user(
            username='superuser1', password='pass123',
            first_name='Super', last_name='User',
            role='', email='super@test.com', is_staff=True, is_superuser=True
        )
        # Student sends messages to both rooms
        self.client.login(username='student1', password='pass123')
        self.client.post('/chat/send/',
            data=json.dumps({'room': 'support', 'message_text': 'Support msg'}),
            content_type='application/json'
        )
        self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Teacher msg'}),
            content_type='application/json'
        )

        # Superuser with empty role should see messages in both rooms
        self.client.login(username='superuser1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        support_texts = [m['message_text'] for m in data['messages']]
        self.assertIn('Support msg', support_texts)

        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        teacher_texts = [m['message_text'] for m in data['messages']]
        self.assertIn('Teacher msg', teacher_texts)

    def test_chat_send_and_load_full_flow(self):
        """Full flow: student sends, admin sees in correct room, admin replies, student sees reply."""
        # Student sends to support
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'support', 'message_text': 'Help me!'}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()['status'], 'ok')

        # Admin loads support — should see the message
        self.client.login(username='admin1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        self.assertTrue(any(m['message_text'] == 'Help me!' for m in data['messages']))

        # Admin replies to student
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'support', 'message_text': 'We will help!', 'recipient_id': self.student.id}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)

        # Student loads support — should see admin reply
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        self.assertTrue(any(m['message_text'] == 'We will help!' for m in data['messages']))

    # ---- Outbound delivery: admin/teacher broadcast without recipient_id ----

    def test_admin_broadcast_to_support_without_recipient(self):
        """Admin sends to support without recipient_id — student should see it as broadcast."""
        # Admin sends broadcast to support (no recipient_id)
        self.client.login(username='admin1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'support', 'message_text': 'Announcement for all!'}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        msg = ChatMessage.objects.first()
        self.assertIsNone(msg.recipient)  # Broadcast, no specific recipient

        # Student loads support — should see the broadcast
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        self.assertTrue(any(m['message_text'] == 'Announcement for all!' for m in data['messages']))

    def test_teacher_broadcast_to_teacher_room_without_recipient(self):
        """Teacher sends to teacher room without recipient_id — student should see it as broadcast."""
        # Teacher sends broadcast to teacher room (no recipient_id)
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Class announcement!'}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        msg = ChatMessage.objects.first()
        self.assertIsNone(msg.recipient)  # Broadcast, no specific recipient

        # Student loads teacher room — should see the broadcast
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        self.assertTrue(any(m['message_text'] == 'Class announcement!' for m in data['messages']))

    # ---- Room isolation with replies ----

    def test_teacher_reply_does_not_leak_to_support(self):
        """Teacher reply in teacher room must not appear in support room."""
        # Student sends to teacher
        self.client.login(username='student1', password='pass123')
        self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Teacher Q'}),
            content_type='application/json'
        )

        # Teacher replies
        self.client.login(username='teacher1', password='pass123')
        self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Teacher A', 'recipient_id': self.student.id}),
            content_type='application/json'
        )

        # Student loads support — should NOT see teacher room messages
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=50')
        data = resp.json()
        support_texts = [m['message_text'] for m in data['messages']]
        self.assertNotIn('Teacher Q', support_texts)
        self.assertNotIn('Teacher A', support_texts)

    def test_support_reply_does_not_leak_to_teacher(self):
        """Admin reply in support room must not appear in teacher room."""
        # Student sends to support
        self.client.login(username='student1', password='pass123')
        self.client.post('/chat/send/',
            data=json.dumps({'room': 'support', 'message_text': 'Support Q'}),
            content_type='application/json'
        )

        # Admin replies
        self.client.login(username='admin1', password='pass123')
        self.client.post('/chat/send/',
            data=json.dumps({'room': 'support', 'message_text': 'Support A', 'recipient_id': self.student.id}),
            content_type='application/json'
        )

        # Student loads teacher — should NOT see support room messages
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        data = resp.json()
        teacher_texts = [m['message_text'] for m in data['messages']]
        self.assertNotIn('Support Q', teacher_texts)
        self.assertNotIn('Support A', teacher_texts)

    # ---- Multiple students messaging same teacher ----

    def test_teacher_sees_multiple_students(self):
        """Teacher should see messages from multiple students in their class."""
        student2 = User.objects.create_user(
            username='student2', password='pass123',
            first_name='Maria', last_name='Ivanova',
            role='student', email='student2@test.com'
        )
        self.school_class.students.add(student2)

        # Both students send messages
        self.client.login(username='student1', password='pass123')
        self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'From student1'}),
            content_type='application/json'
        )

        self.client.login(username='student2', password='pass123')
        self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'From student2'}),
            content_type='application/json'
        )

        # Teacher loads teacher room — should see both
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        texts = [m['message_text'] for m in data['messages']]
        self.assertIn('From student1', texts)
        self.assertIn('From student2', texts)

    # ---- Admin reply in teacher room ----

    def test_admin_reply_in_teacher_room_visible_to_student(self):
        """Admin can reply in teacher room and student should see it there."""
        # Student sends to teacher
        self.client.login(username='student1', password='pass123')
        self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Question for teacher'}),
            content_type='application/json'
        )

        # Admin replies in teacher room (monitoring)
        self.client.login(username='admin1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Admin note', 'recipient_id': self.student.id}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)

        # Student loads teacher room — should see admin's reply
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        data = resp.json()
        self.assertTrue(any(m['message_text'] == 'Admin note' for m in data['messages']))

    # ---- Full bi-directional teacher flow without recipient_id on student side ----

    # ---- Teacher room visibility: both teacher AND admin see student messages ----

    def test_teacher_room_visible_to_teacher_and_admin(self):
        """Student sends to teacher room — both the assigned teacher and admin must see it in teacher room."""
        # Student sends to teacher room
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Teacher room message'}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)

        # Teacher loads teacher room — should see the message
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        teacher_texts = [m['message_text'] for m in data['messages']]
        self.assertIn('Teacher room message', teacher_texts)

        # Admin loads teacher room — should ALSO see the message
        self.client.login(username='admin1', password='pass123')
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        admin_texts = [m['message_text'] for m in data['messages']]
        self.assertIn('Teacher room message', admin_texts)

    def test_teacher_room_not_in_support_room(self):
        """Messages in teacher room must NOT appear in support room for any role."""
        # Student sends to teacher room
        self.client.login(username='student1', password='pass123')
        self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Only in teacher room'}),
            content_type='application/json'
        )

        # Teacher loads support — should NOT see teacher room message
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=50')
        data = resp.json()
        support_texts = [m['message_text'] for m in data['messages']]
        self.assertNotIn('Only in teacher room', support_texts)

        # Admin loads support — should NOT see teacher room message
        self.client.login(username='admin1', password='pass123')
        resp = self.client.get('/chat/load/?room=support&limit=50')
        data = resp.json()
        support_texts = [m['message_text'] for m in data['messages']]
        self.assertNotIn('Only in teacher room', support_texts)

    def test_full_teacher_flow_student_no_recipient(self):
        """Student sends to teacher (no recipient_id needed), teacher replies with recipient_id, student sees reply."""
        # Student sends to teacher (no recipient_id — backend auto-resolves)
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'How do I solve this?'}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        msg = ChatMessage.objects.get(message_text='How do I solve this?')
        self.assertEqual(msg.recipient, self.teacher)  # Backend auto-resolved

        # Teacher sees the message
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        data = resp.json()
        self.assertTrue(any(m['message_text'] == 'How do I solve this?' for m in data['messages']))

        # Teacher replies with recipient_id
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Read chapter 5', 'recipient_id': self.student.id}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)

        # Student sees teacher reply
        self.client.login(username='student1', password='pass123')
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        data = resp.json()
        self.assertTrue(any(m['message_text'] == 'Read chapter 5' for m in data['messages']))

    # ---- Issue: Teacher's own message visibility ----

    def test_teacher_sees_own_message_in_teacher_room(self):
        """Teacher sends a message in teacher room — should see it when loading chat."""
        # Teacher sends a message in teacher room
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Class announcement!'}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()['status'], 'ok')

        # Teacher loads teacher room — should see their own message
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        texts = [m['message_text'] for m in data['messages']]
        self.assertIn('Class announcement!', texts)
        # Verify it's marked as their own
        own_msg = [m for m in data['messages'] if m['message_text'] == 'Class announcement!'][0]
        self.assertTrue(own_msg['is_mine'])

    def test_teacher_sees_own_message_in_support_room(self):
        """Teacher sends a message in support room — should see it when loading chat."""
        # Teacher sends a message in support room
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'support', 'message_text': 'Support note from teacher'}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)

        # Teacher loads support room — should see their own message
        resp = self.client.get('/chat/load/?room=support&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        texts = [m['message_text'] for m in data['messages']]
        self.assertIn('Support note from teacher', texts)

    def test_teacher_sees_own_message_after_refresh(self):
        """Teacher's own messages persist and appear after a fresh load (simulating page refresh)."""
        # Teacher sends a reply to a student
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Reply to student', 'recipient_id': self.student.id}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)

        # Simulate page refresh — new request to load messages
        resp = self.client.get('/chat/load/?room=teacher&limit=50')
        data = resp.json()
        self.assertEqual(data['status'], 'ok')
        texts = [m['message_text'] for m in data['messages']]
        self.assertIn('Reply to student', texts)

    # ---- Issue: Admin message deletion ----

    def test_admin_delete_message(self):
        """Admin can delete a chat message."""
        # Student sends a message
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'support', 'message_text': 'Delete me!'}),
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        msg_id = resp.json()['message_id']

        # Admin deletes the message
        self.client.login(username='admin1', password='pass123')
        resp = self.client.post('/chat/delete/%d/' % msg_id)
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'ok')

        # Verify message is gone
        self.assertEqual(ChatMessage.objects.filter(id=msg_id).count(), 0)

        # Admin loads support — should NOT see the deleted message
        resp = self.client.get('/chat/load/?room=support&limit=50')
        data = resp.json()
        texts = [m['message_text'] for m in data['messages']]
        self.assertNotIn('Delete me!', texts)

    def test_student_cannot_delete_message(self):
        """Student should not be able to delete messages (403 Forbidden)."""
        # Student sends a message
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'support', 'message_text': 'Protected message'}),
            content_type='application/json'
        )
        msg_id = resp.json()['message_id']

        # Student tries to delete — should be forbidden
        resp = self.client.post('/chat/delete/%d/' % msg_id)
        self.assertEqual(resp.status_code, 403)

        # Message should still exist
        self.assertEqual(ChatMessage.objects.filter(id=msg_id).count(), 1)

    def test_teacher_cannot_delete_message(self):
        """Teacher (non-staff) should not be able to delete messages (403 Forbidden)."""
        # Student sends a message
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Protected from teacher'}),
            content_type='application/json'
        )
        msg_id = resp.json()['message_id']

        # Teacher tries to delete — should be forbidden
        self.client.login(username='teacher1', password='pass123')
        resp = self.client.post('/chat/delete/%d/' % msg_id)
        self.assertEqual(resp.status_code, 403)

        # Message should still exist
        self.assertEqual(ChatMessage.objects.filter(id=msg_id).count(), 1)

    def test_admin_delete_nonexistent_message(self):
        """Admin trying to delete a nonexistent message should get 404."""
        self.client.login(username='admin1', password='pass123')
        resp = self.client.post('/chat/delete/99999/')
        self.assertEqual(resp.status_code, 404)

    def test_admin_delete_message_in_teacher_room(self):
        """Admin can delete messages in teacher room as well."""
        # Student sends to teacher room
        self.client.login(username='student1', password='pass123')
        resp = self.client.post('/chat/send/',
            data=json.dumps({'room': 'teacher', 'message_text': 'Delete in teacher room'}),
            content_type='application/json'
        )
        msg_id = resp.json()['message_id']

        # Admin deletes
        self.client.login(username='admin1', password='pass123')
        resp = self.client.post('/chat/delete/%d/' % msg_id)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()['status'], 'ok')
        self.assertEqual(ChatMessage.objects.filter(id=msg_id).count(), 0)
