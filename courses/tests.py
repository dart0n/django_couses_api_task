from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from datetime import date, timedelta
from .models import Course


class CourseModelTest(TestCase):
    """Test cases for Course model."""

    def setUp(self):
        self.course = Course.objects.create(
            title="Python Basics",
            start_date=date(2024, 1, 1),
            end_date=date(2024, 1, 31),
            number_of_lectures=10,
        )

    def test_course_creation(self):
        """Test course creation."""
        self.assertEqual(self.course.title, "Python Basics")
        self.assertEqual(self.course.number_of_lectures, 10)
        self.assertIsNotNone(self.course.created_at)

    def test_course_str(self):
        """Test course string representation."""
        self.assertEqual(str(self.course), "Python Basics")


class CourseAPITest(TestCase):
    """Test cases for Course API endpoints."""

    def setUp(self):
        self.client = APIClient()
        self.course_data = {
            "title": "Django Advanced",
            "start_date": "2024-02-01",
            "end_date": "2024-02-28",
            "number_of_lectures": 15,
        }
        self.course = Course.objects.create(
            title="Python Basics",
            start_date=date(2024, 1, 1),
            end_date=date(2024, 1, 31),
            number_of_lectures=10,
        )

    def test_create_course(self):
        """Test creating a new course."""
        url = reverse("course-list")
        response = self.client.post(url, self.course_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Course.objects.count(), 2)
        self.assertEqual(response.data["title"], self.course_data["title"])

    def test_list_courses(self):
        """Test listing all courses."""
        url = reverse("course-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        results = response.data.get("results", response.data)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["title"], self.course.title)

    def test_retrieve_course(self):
        """Test retrieving a specific course."""
        url = reverse("course-detail", kwargs={"pk": self.course.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], self.course.title)
        self.assertEqual(
            response.data["number_of_lectures"], self.course.number_of_lectures
        )

    def test_update_course(self):
        """Test updating a course."""
        url = reverse("course-detail", kwargs={"pk": self.course.pk})
        updated_data = {
            "title": "Updated Python Basics",
            "start_date": "2024-01-01",
            "end_date": "2024-01-31",
            "number_of_lectures": 12,
        }
        response = self.client.put(url, updated_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.course.refresh_from_db()
        self.assertEqual(self.course.title, "Updated Python Basics")
        self.assertEqual(self.course.number_of_lectures, 12)

    def test_partial_update_course(self):
        """Test partially updating a course."""
        url = reverse("course-detail", kwargs={"pk": self.course.pk})
        updated_data = {"title": "Partially Updated Title"}
        response = self.client.patch(url, updated_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.course.refresh_from_db()
        self.assertEqual(self.course.title, "Partially Updated Title")

    def test_delete_course(self):
        """Test deleting a course."""
        url = reverse("course-detail", kwargs={"pk": self.course.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Course.objects.count(), 0)

    def test_search_course_by_title(self):
        """Test searching courses by title."""
        Course.objects.create(
            title="JavaScript Fundamentals",
            start_date=date(2024, 3, 1),
            end_date=date(2024, 3, 31),
            number_of_lectures=8,
        )
        url = reverse("course-list")
        response = self.client.get(url, {"title": "Python"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        results = response.data.get("results", response.data)
        self.assertEqual(len(results), 1)
        self.assertIn("Python", results[0]["title"])

    def test_filter_course_by_start_date(self):
        """Test filtering courses by start date."""
        Course.objects.create(
            title="Advanced Django",
            start_date=date(2024, 3, 1),
            end_date=date(2024, 3, 31),
            number_of_lectures=20,
        )
        url = reverse("course-list")
        response = self.client.get(url, {"start_date": "2024-02-01"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        results = response.data.get("results", response.data)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["title"], "Advanced Django")

    def test_filter_course_by_end_date(self):
        """Test filtering courses by end date."""
        Course.objects.create(
            title="React Basics",
            start_date=date(2024, 3, 1),
            end_date=date(2024, 3, 31),
            number_of_lectures=12,
        )
        url = reverse("course-list")
        response = self.client.get(url, {"end_date": "2024-01-31"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        results = response.data.get("results", response.data)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["title"], "Python Basics")

    def test_search_endpoint(self):
        """Test the search endpoint."""
        Course.objects.create(
            title="Vue.js Advanced",
            start_date=date(2024, 4, 1),
            end_date=date(2024, 4, 30),
            number_of_lectures=15,
        )
        url = reverse("course-search")
        response = self.client.get(url, {"title": "Vue"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertIn("Vue", response.data[0]["title"])

    def test_search_with_multiple_filters(self):
        """Test search with multiple filters."""
        Course.objects.create(
            title="Python Advanced",
            start_date=date(2024, 3, 1),
            end_date=date(2024, 3, 31),
            number_of_lectures=20,
        )
        url = reverse("course-list")
        response = self.client.get(
            url, {"title": "Python", "start_date": "2024-01-01", "end_date": "2024-02-28"}
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        results = response.data.get("results", response.data)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["title"], "Python Basics")

    def test_validation_end_date_before_start_date(self):
        """Test validation: end_date must be after start_date."""
        invalid_data = {
            "title": "Invalid Course",
            "start_date": "2024-02-01",
            "end_date": "2024-01-01",
            "number_of_lectures": 10,
        }
        url = reverse("course-list")
        response = self.client.post(url, invalid_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("end_date", response.data)

    def test_validation_number_of_lectures_minimum(self):
        """Test validation: number_of_lectures must be at least 1."""
        invalid_data = {
            "title": "Invalid Course",
            "start_date": "2024-01-01",
            "end_date": "2024-01-31",
            "number_of_lectures": 0,
        }
        url = reverse("course-list")
        response = self.client.post(url, invalid_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
