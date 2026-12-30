from django.db import models
from django.utils.text import slugify


class FacultyMember(models.Model):
    ROLE_CHOICES = [
        ('dean', 'Dean'),
        ('hod', 'HOD'),
        ('coordinator', 'Co-ordinator'),
        ('faculty', 'Faculty'),
    ]

    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    role_type = models.CharField(max_length=20, choices=ROLE_CHOICES, default='faculty')
    designation = models.CharField(max_length=150, default='Assistant Professor')
    specialization = models.CharField(max_length=150, default='Computer Science & Engineering')
    qualification = models.CharField(max_length=200, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    linkedin_url = models.URLField(blank=True)
    bio = models.TextField(blank=True, help_text='Short biography and research interests.')
    photo = models.ImageField(upload_to='faculty/', blank=True, null=True)
    display_order = models.PositiveIntegerField(default=10)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order', 'name']
        verbose_name = 'Faculty Member'
        verbose_name_plural = 'Faculty & Leadership'

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            idx = 1
            while FacultyMember.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base_slug}-{idx}'
                idx += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.name} ({self.get_role_type_display()})'
