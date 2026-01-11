from rest_framework.permissions import BasePermission


class IsInstructor(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and \
            request.user.role == "instructor"


class IsCourseInstructor(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.instructor == request.user


class IsModuleInstructor(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.course.instructor == request.user


class IsLessonInstructor(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.module.course.instructor == request.user


class IsStudent(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "student"


class IsEnrolledStudent(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.student == request.user
