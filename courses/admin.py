from django.contrib import admin
from .models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ["title", "start_date", "end_date", "number_of_lectures", "created_at"]
    list_filter = ["start_date", "end_date", "created_at"]
    search_fields = ["title"]
    date_hierarchy = "start_date"
