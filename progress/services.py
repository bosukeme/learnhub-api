from enrollments.models import Enrollment
from django.utils import timezone
from courses.models import Lesson
from progress.models import LessonProgress


def calculate_course_completion(student, course):
    total_lessons = Lesson.objects.filter(
        module__course=course
    ).count()

    if total_lessons == 0:
        return 0

    completed_lessons = LessonProgress.objects.filter(
        student=student,
        lesson__module__course=course,
        completed=True
    ).count()

    return round((completed_lessons / total_lessons) * 100, 2)


def mark_course_completed_if_needed(student, course, completion_percentage):
    if completion_percentage != 100:
        return

    enrollment = Enrollment.objects.filter(
        student=student,
        course=course
    ).first()

    if not enrollment:
        return

    if not enrollment.completed:
        enrollment.completed = True
        enrollment.completed_at = timezone.now()
        enrollment.save()
