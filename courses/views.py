from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils.dateparse import parse_date
from .models import Course
from .serializers import CourseSerializer


class CourseViewSet(viewsets.ModelViewSet):
    """
    ViewSet for viewing and editing Course instances.

    Provides CRUD operations:
    - list: Get all courses
    - retrieve: Get course by id
    - create: Add a new course
    - update: Update course (full)
    - partial_update: Update course (partial)
    - destroy: Delete course
    - search: Search courses by name and filter by dates
    """

    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    def get_queryset(self):
        """Optionally filter by search query parameters."""
        queryset = Course.objects.all()
        title = self.request.query_params.get("title", None)
        start_date = self.request.query_params.get("start_date", None)
        end_date = self.request.query_params.get("end_date", None)

        if title:
            queryset = queryset.filter(title__icontains=title)

        if start_date:
            try:
                start_date_parsed = parse_date(start_date)
                if start_date_parsed:
                    queryset = queryset.filter(start_date__gte=start_date_parsed)
            except (ValueError, TypeError):
                pass

        if end_date:
            try:
                end_date_parsed = parse_date(end_date)
                if end_date_parsed:
                    queryset = queryset.filter(end_date__lte=end_date_parsed)
            except (ValueError, TypeError):
                pass

        return queryset

    @action(detail=False, methods=["get"], url_path="search")
    def search(self, request):
        """
        Search for courses by name and filter by dates.

        Query parameters:
        - title: Search by course title (case-insensitive partial match)
        - start_date: Filter courses with start_date >= this date
        - end_date: Filter courses with end_date <= this date
        """
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
