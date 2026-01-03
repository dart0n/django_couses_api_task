from django.db import models
from django.core.validators import MinValueValidator


class Course(models.Model):
    """Course model representing a course in the catalog."""

    title = models.CharField(max_length=200, db_index=True)
    start_date = models.DateField()
    end_date = models.DateField()
    number_of_lectures = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["start_date", "end_date"]),
        ]

    def __str__(self):
        return self.title

    def clean(self):
        """Validate that end_date is after start_date."""
        from django.core.exceptions import ValidationError

        if self.end_date and self.start_date:
            if self.end_date < self.start_date:
                raise ValidationError(
                    {"end_date": "End date must be after start date."}
                )
