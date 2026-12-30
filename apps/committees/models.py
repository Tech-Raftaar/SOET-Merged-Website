from django.db import models
from django.utils.text import slugify


class Committee(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    is_special_team = models.BooleanField(
        default=False,
        help_text='Enable for SOET Tech Raftaar to show Team Projects & Achievements.'
    )
    purpose_and_responsibilities = models.TextField(blank=True)
    grievance_process = models.TextField(
        blank=True,
        help_text='Step-by-step grievance redressal or contact instructions.'
    )
    contact_email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=50, blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order', 'name']
        verbose_name = 'Committee / Team'
        verbose_name_plural = 'Committees & Tech Raftaar'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class CommitteeMember(models.Model):
    committee = models.ForeignKey(Committee, on_delete=models.CASCADE, related_name='members')
    name = models.CharField(max_length=150)
    role = models.CharField(max_length=100, default='Member', help_text='e.g. Coordinator, Co-ordinator, Member')
    designation = models.CharField(max_length=150, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'id']
        verbose_name = 'Committee Member'
        verbose_name_plural = 'Approved Members'

    def __str__(self):
        return f'{self.name} ({self.role})'


class TeamProject(models.Model):
    committee = models.ForeignKey(Committee, on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    year = models.CharField(max_length=20, blank=True)
    image = models.ImageField(upload_to='teams/projects/', blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', '-id']
        verbose_name = 'Team Project'
        verbose_name_plural = 'Team Projects'

    def __str__(self):
        return self.title


class TeamAchievement(models.Model):
    committee = models.ForeignKey(Committee, on_delete=models.CASCADE, related_name='achievements')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    year = models.CharField(max_length=20, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', '-id']
        verbose_name = 'Team Achievement'
        verbose_name_plural = 'Team Achievements'

    def __str__(self):
        return self.title
