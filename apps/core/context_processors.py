from .models import QuickLink, SiteSettings


def site_context(request):
    settings_obj = SiteSettings.objects.first()
    quick_links = QuickLink.objects.all()
    return {
        'site_settings': settings_obj,
        'footer_quick_links': quick_links,
    }
