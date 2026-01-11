from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import AllowAny, IsAuthenticated
from drf_spectacular.utils import extend_schema

from .models import Course, Module, Lesson
from .serializers import (
    CourseSerializer, CourseCreateSerializer, ModuleSerializer,
    ModuleCreateSerializer, LessonSerializer, LessonCreateSerializer
)
from .permissions import (
    IsInstructor, IsCourseInstructor, IsModuleInstructor, IsLessonInstructor
)


@extend_schema(tags=["Course"])
class CourseViewSet(ModelViewSet):
    queryset = Course.objects.select_related("instructor")
    serializer_class = CourseSerializer

    def get_permissions(self):
        if self.action == "create":
            return [IsAuthenticated(), IsInstructor()]
        elif self.action in ["update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsCourseInstructor()]
        elif self.action in ["list", "retrieve"]:
            return [AllowAny()]
        return super().get_permissions()

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return CourseCreateSerializer
        return CourseSerializer

    def get_queryset(self):
        if self.request.user.is_authenticated and \
                self.request.user.role == "instructor":
            return Course.objects.filter(instructor=self.request.user)
        return Course.objects.filter(is_published=True)

    def perform_create(self, serializer):
        serializer.save(instructor=self.request.user)


@extend_schema(tags=["Module"])
class ModuleViewSet(ModelViewSet):
    queryset = Module.objects.all()

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return ModuleCreateSerializer
        return ModuleSerializer

    def get_permissions(self):
        if self.action in ["create"]:
            return [IsAuthenticated(), IsInstructor()]
        elif self.action in ["update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsModuleInstructor()]
        elif self.action in ["list", "retrieve"]:
            return [AllowAny()]
        return super().get_permissions()


@extend_schema(tags=["Lesson"])
class LessonViewSet(ModelViewSet):
    queryset = Lesson.objects.all()

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return LessonCreateSerializer
        return LessonSerializer

    def get_permissions(self):
        if self.action in ["create"]:
            return [IsAuthenticated(), IsInstructor()]
        elif self.action in ["update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsLessonInstructor()]
        elif self.action in ["list", "retrieve"]:
            return [AllowAny()]
        return super().get_permissions()
