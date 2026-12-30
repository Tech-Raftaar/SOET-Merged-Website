from django.db import models


class SiteSettings(models.Model):
    university_name = models.CharField(max_length=200, default='Sanskaram University')
    department_name = models.CharField(max_length=200, default='School of Engineering & Technology')
    tagline = models.CharField(max_length=255, default='Shaping Engineers, Advancing Innovations')
    university_logo = models.ImageField(upload_to='branding/', blank=True, null=True)
    tech_raftaar_logo = models.ImageField(upload_to='branding/', blank=True, null=True)
    intro_video = models.FileField(
        upload_to='intro/',
        blank=True,
        null=True,
        help_text='MP4 background video for the full-screen opening intro animation.'
    )
    intro_enabled = models.BooleanField(
        default=True,
        help_text='Enable or disable the opening video intro on the homepage.'
    )
    top_email = models.EmailField(default='soet@sanskaramuniversity.ac.in')
    top_phone = models.CharField(max_length=50, default='+91 1251-200000')
    address = models.TextField(
        default='Department of Engineering & Technology, Sanskaram University, Jhajjar, Haryana'
    )
    office_hours = models.CharField(max_length=120, default='Mon – Sat: 9:00 AM – 5:00 PM')
    maps_embed_url = models.TextField(
        blank=True,
        help_text='Google Maps embed iframe src URL (optional).'
    )
    maps_link_url = models.URLField(
        blank=True,
        default='https://maps.google.com/?q=Sanskaram+University+Jhajjar+Haryana',
        help_text='Direct link for "View large on Maps".'
    )
    twitter_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    footer_text = models.CharField(
        max_length=255,
        default='© 2026 Sanskaram University — School of Engineering & Technology. All rights reserved.'
    )
    footer_credits = models.CharField(
        max_length=255,
        default='Dept. of CSE | SOET Web Team'
    )

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return f'{self.university_name} — {self.department_name}'


class DepartmentProfile(models.Model):
    opening_video = models.FileField(
        upload_to='department/videos/',
        blank=True,
        null=True,
        help_text='MP4 or WebM video played as the homepage opening animation.'
    )
    opening_video_enabled = models.BooleanField(
        default=True,
        help_text='Show the opening video animation when visitors land on the homepage.'
    )
    hero_image = models.ImageField(upload_to='department/', blank=True, null=True)
    hero_title = models.CharField(max_length=200, default='Engineering and Technology')
    hero_subtitle = models.CharField(max_length=255, default='Shaping Engineers, Advancing Innovations')
    about_summary = models.TextField(
        default=(
            'The School of Engineering & Technology (SOET) at Sanskaram University is committed '
            'to excellence in technical education, interdisciplinary research, and industry-aligned '
            'innovation. Our programs empower students with strong theoretical foundations and '
            'hands-on engineering skills.'
        )
    )
    about_image = models.ImageField(upload_to='department/', blank=True, null=True)
    vision = models.TextField(
        default=(
            'To emerge as a center of excellence in engineering education and research, '
            'nurturing ethical, innovative, and globally competent technologists.'
        )
    )
    mission = models.TextField(
        default=(
            'To provide outcome-based technical education, foster industry-academia collaboration, '
            'promote interdisciplinary research, and instill lifelong learning and leadership values.'
        )
    )
    dean_message = models.TextField(
        default=(
            'Welcome to the School of Engineering & Technology at Sanskaram University. '
            'We focus on blending rigorous engineering fundamentals with real-world problem solving, '
            'modern laboratories, and mentorship from dedicated faculty.'
        )
    )
    hod_message = models.TextField(
        default=(
            'Our department strives to create an intellectually vibrant environment where students '
            'build strong analytical abilities, participate in hackathons and research, and graduate '
            'ready for leading careers in technology.'
        )
    )

    class Meta:
        verbose_name = 'About, Vision & Messages'
        verbose_name_plural = 'About, Vision & Messages'

    def __str__(self):
        return self.hero_title


class Laboratory(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='labs/', blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order', 'name']
        verbose_name = 'Laboratory'
        verbose_name_plural = 'Laboratories'

    def __str__(self):
        return self.name


class AchievementStat(models.Model):
    label = models.CharField(max_length=120)
    value = models.CharField(max_length=40, help_text='e.g. 10+, 20+, 500+')
    icon_name = models.CharField(
        max_length=50,
        default='award',
        help_text='Lucide/SVG key: book, rocket, building, award'
    )
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'id']
        verbose_name = 'Achievement Stat'
        verbose_name_plural = 'Achievement Stats'

    def __str__(self):
        return f'{self.label}: {self.value}'


class DepartmentHighlight(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    image = models.ImageField(upload_to='highlights/', blank=True, null=True)
    link_url = models.CharField(max_length=255, blank=True, default='/about/#infrastructure')
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'id']
        verbose_name = 'Department Highlight'
        verbose_name_plural = 'Department Highlights'

    def __str__(self):
        return self.title


class Collaborator(models.Model):
    name = models.CharField(max_length=150)
    logo = models.ImageField(upload_to='collaborators/')
    website_url = models.URLField(blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order', 'name']
        verbose_name = 'Collaborator'
        verbose_name_plural = 'Collaborators'

    def __str__(self):
        return self.name


class QuickLink(models.Model):
    label = models.CharField(max_length=120)
    url = models.URLField()
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'label']
        verbose_name = 'Quick Link'
        verbose_name_plural = 'Quick Links'

    def __str__(self):
        return self.label
