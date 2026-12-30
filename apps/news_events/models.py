from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class Notice(models.Model):
    CATEGORY_CHOICES = [
        ('academic', 'Academic'),
        ('examination', 'Examination'),
        ('administration', 'Administration'),
    ]

    title = models.CharField(max_length=255)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='academic')
    published_date = models.DateField(default=timezone.now)
    summary = models.TextField(blank=True)
    attachment = models.FileField(upload_to='notices/', blank=True, null=True)
    is_pinned = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-is_pinned', '-published_date', '-id']
        verbose_name = 'Official Notice'
        verbose_name_plural = 'Official Notices'

    def __str__(self):
        return f'{self.title} ({self.published_date})'


class Event(models.Model):
    CATEGORY_CHOICES = [
        ('competition', 'Competitions'),
        ('workshop', 'Workshops & Seminars'),
        ('function', 'Functions & Activities'),
        ('report', 'Event Reports'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='function')
    event_date = models.DateField(default=timezone.now)
    event_time = models.CharField(max_length=60, blank=True, default='10:00 AM')
    venue = models.CharField(max_length=150, blank=True, default='University Auditorium')
    summary = models.TextField(blank=True)
    details = models.TextField(blank=True, help_text='Full event description shown on the detail view.')
    cover_image = models.ImageField(upload_to='events/covers/', blank=True, null=True)
    is_upcoming = models.BooleanField(default=False)
    is_featured_home = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-is_upcoming', '-event_date', '-id']
        verbose_name = 'Event & Activity'
        verbose_name_plural = 'Events & Activities'

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            idx = 1
            while Event.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base_slug}-{idx}'
                idx += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class EventImage(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='events/gallery/')
    caption = models.CharField(max_length=200, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'id']
        verbose_name = 'Event Gallery Image'
        verbose_name_plural = 'Event Gallery Images'

    def __str__(self):
        return f'{self.event.title} — Photo {self.id}'
