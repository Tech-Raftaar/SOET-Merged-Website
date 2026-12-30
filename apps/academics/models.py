from django.db import models
from django.utils.text import slugify


class Program(models.Model):
    LEVEL_CHOICES = [
        ('ug', 'Undergraduate'),
        ('pg', 'Postgraduate'),
    ]

    name = models.CharField(max_length=100, help_text='e.g. B.Tech, BCA, MCA, M.Tech')
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    level = models.CharField(max_length=10, choices=LEVEL_CHOICES, default='ug')
    duration = models.CharField(max_length=50, default='4 Years')
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order', 'name']
        verbose_name = 'Program'
        verbose_name_plural = 'Programs'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Branch(models.Model):
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='branches')
    name = models.CharField(max_length=150, help_text='e.g. CSE, AI/ML, Cyber Security')
    code = models.CharField(max_length=30, blank=True)
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['program', 'display_order', 'name']
        verbose_name = 'Branch / Specialization'
        verbose_name_plural = 'Branches & Specializations'

    def __str__(self):
        return f'{self.program.name} — {self.name}'


class AcademicDocument(models.Model):
    DOC_TYPE_CHOICES = [
        ('syllabus', 'Curriculum & Syllabus'),
        ('pyq', "Previous Year Question Paper (PYQ)"),
        ('notes', 'Notes & Lab Manual'),
        ('calendar', 'Academic Calendar'),
        ('rules', 'Rules & Regulations'),
    ]

    doc_type = models.CharField(max_length=20, choices=DOC_TYPE_CHOICES, default='syllabus')
    title = models.CharField(
        max_length=200,
        help_text='Subject Name (for Syllabus/PYQ/Notes) or Document Title (for Calendar/Rules).'
    )
    subject_code = models.CharField(max_length=50, blank=True)
    program = models.ForeignKey(
        Program, on_delete=models.SET_NULL, null=True, blank=True,
        help_text='Leave blank for department-wide Calendar or Rules.'
    )
    branch = models.ForeignKey(
        Branch, on_delete=models.SET_NULL, null=True, blank=True
    )
    semester = models.PositiveSmallIntegerField(
        null=True, blank=True,
        choices=[(i, f'Semester {i}') for i in range(1, 9)]
    )
    academic_year = models.CharField(max_length=30, blank=True, help_text='e.g. 2025-26')
    file = models.FileField(upload_to='academics/docs/', blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['doc_type', 'semester', 'title']
        verbose_name = 'Academic Document'
        verbose_name_plural = 'Syllabus, PYQs & Documents'

    def __str__(self):
        return f'[{self.get_doc_type_display()}] {self.title}'
