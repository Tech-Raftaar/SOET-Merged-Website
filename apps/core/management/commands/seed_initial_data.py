import shutil
from datetime import date
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from apps.academics.models import AcademicDocument, Branch, Program
from apps.committees.models import (
    Committee,
    CommitteeMember,
    TeamAchievement,
    TeamProject,
)
from apps.core.models import (
    AchievementStat,
    Collaborator,
    DepartmentHighlight,
    DepartmentProfile,
    Laboratory,
    QuickLink,
    SiteSettings,
)
from apps.news_events.models import Event, EventImage, Notice
from apps.people.models import FacultyMember


class Command(BaseCommand):
    help = 'Seed initial SOET website data and copy existing workspace assets into media/.'

    def copy_to_media(self, src_path: Path, rel_dest: str) -> str:
        dest_path = Path(settings.MEDIA_ROOT) / rel_dest
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        if src_path.exists() and not dest_path.exists():
            shutil.copy2(src_path, dest_path)
        return rel_dest

    def handle(self, *args, **options):
        base_dir = Path(settings.BASE_DIR)

        # 1. SiteSettings & DepartmentProfile
        uni_logo_src = base_dir / 'sanskaram university logo.jpeg'
        uni_logo_rel = self.copy_to_media(uni_logo_src, 'branding/sanskaram_university_logo.jpeg') if uni_logo_src.exists() else ''
        tr_logo_src = base_dir / 'tech raftaar logo.jpeg'
        tr_logo_rel = self.copy_to_media(tr_logo_src, 'branding/tech_raftaar_logo.jpeg') if tr_logo_src.exists() else ''
        intro_vid_path = Path(settings.MEDIA_ROOT) / 'intro' / 'opening_intro.mp4'
        intro_vid_rel = 'intro/opening_intro.mp4' if intro_vid_path.exists() else ''

        site_obj, _ = SiteSettings.objects.get_or_create(
            pk=1,
            defaults={
                'university_name': 'Sanskaram University',
                'department_name': 'School of Engineering & Technology',
                'tagline': 'Shaping Engineers, Advancing Innovations',
                'university_logo': uni_logo_rel,
                'tech_raftaar_logo': tr_logo_rel,
                'intro_video': intro_vid_rel,
                'intro_enabled': True,
                'top_email': 'soet@sanskaramuniversity.ac.in',
                'top_phone': '+91-7056999201, +91-7056999202',
                'address': 'Department of Engineering & Technology, Sanskaram University, Jhajjar, Haryana',
                'office_hours': 'Mon – Sat: 9:00 AM – 5:00 PM',
            },
        )
        updated_fields = []
        if uni_logo_rel and not site_obj.university_logo:
            site_obj.university_logo = uni_logo_rel
            updated_fields.append('university_logo')
        if tr_logo_rel and not site_obj.tech_raftaar_logo:
            site_obj.tech_raftaar_logo = tr_logo_rel
            updated_fields.append('tech_raftaar_logo')
        if intro_vid_rel and not site_obj.intro_video:
            site_obj.intro_video = intro_vid_rel
            updated_fields.append('intro_video')
        if updated_fields:
            site_obj.save(update_fields=updated_fields)
        QuickLink.objects.get_or_create(
            label='Sanskaram University Website',
            defaults={'url': 'https://sanskaramuniversity.ac.in/', 'display_order': 1},
        )

        labs_src = base_dir / 'EVENTImages' / 'Labs.jpeg'
        about_img = self.copy_to_media(labs_src, 'department/labs_overview.jpeg') if labs_src.exists() else ''
        hero_src = base_dir / 'EVENTImages' / 'InternationalConference.jpeg'
        hero_img = self.copy_to_media(hero_src, 'department/hero_banner.jpeg') if hero_src.exists() else ''

        opening_video_rel = 'department/videos/opening_animation.mp4' if (Path(settings.MEDIA_ROOT) / 'department/videos/opening_animation.mp4').exists() else ''

        profile_obj, _ = DepartmentProfile.objects.get_or_create(
            pk=1,
            defaults={
                'opening_video': opening_video_rel,
                'opening_video_enabled': True,
                'hero_image': hero_img,
                'hero_title': 'Engineering and Technology',
                'hero_subtitle': 'Shaping Engineers, Advancing Innovations',
                'about_image': about_img,
            },
        )
        if opening_video_rel and not profile_obj.opening_video:
            profile_obj.opening_video = opening_video_rel
            profile_obj.save(update_fields=['opening_video'])

        # 2. Laboratories, Highlights, Achievement Stats
        lab_names = [
            ('Apple Lab', 'iOS & macOS application development studio.'),
            ('Microsoft Lab', 'Cloud computing, Azure & enterprise software lab.'),
            ('Robotics Lab', 'Embedded systems, IoT & autonomous robotics laboratory.'),
            ('Engineering Computing Lab', 'High-performance computing & AI/ML lab.'),
        ]
        for idx, (name, desc) in enumerate(lab_names, start=1):
            Laboratory.objects.get_or_create(
                name=name,
                defaults={'description': desc, 'image': about_img, 'display_order': idx},
            )

        stats = [
            ('Research Publications', '10+', 'book', 1),
            ('Student Projects', '20+', 'rocket', 2),
            ('Industry Collaborations', '20+', 'building', 3),
            ('Awards & Recognition', '10+', 'award', 4),
        ]
        for label, value, icon, order in stats:
            AchievementStat.objects.get_or_create(
                label=label,
                defaults={'value': value, 'icon_name': icon, 'display_order': order},
            )

        highlights = [
            ('Modern Infrastructure', 'State-of-the-art Apple, Microsoft, Robotics, and Computing labs.', about_img, '/about/#infrastructure', 1),
            ('Students Projects', 'Hands-on engineering prototypes and innovative student builds.', hero_img, '', 2),
            ('Achievement', 'Hackathon wins, research publications, and industry recognitions.', about_img, '', 3),
            ('Experienced Faculty', 'Dedicated professors, researchers, and industry mentors.', hero_img, '/people/', 4),
            ('Academic Resources', 'Structured syllabus, previous year papers, notes, and lab manuals.', about_img, '/academics/', 5),
            ('Committees & Cells', 'Student support cells, grievance redressal, and SOET Tech Raftaar.', hero_img, '/committees/', 6),
        ]
        for title, desc, img, link, order in highlights:
            DepartmentHighlight.objects.update_or_create(
                title=title,
                defaults={'description': desc, 'image': img, 'link_url': link, 'display_order': order},
            )

        # 3. Collaborators
        collab_dir = base_dir / 'Collaborators Logo'
        if collab_dir.exists():
            for idx, file_path in enumerate(sorted(collab_dir.iterdir()), start=1):
                if file_path.is_file() and file_path.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp'):
                    rel = self.copy_to_media(file_path, f'collaborators/{file_path.name}')
                    clean_name = file_path.stem.replace('_', ' ').title()
                    Collaborator.objects.get_or_create(
                        name=clean_name,
                        defaults={'logo': rel, 'display_order': idx},
                    )

        # 4. Faculty Members
        faculty_dir = base_dir / 'faculty'
        faculty_meta = {
            'ganeshkumardixit': ('Prof. Ganesh Kumar Dixit', 'dean', 'Professor, Dean of SOET', 'Computer Science & Engineering', 'ganesh.engineering@sanskaramuniversity.ac.in', 1),
            'yashpalyadav': ('Prof. Yashpal Yadav', 'faculty', 'Professor', 'AI & Machine Learning', 'yashpal.engineering@sanskaramuniversity.ac.in', 2),
            'nishantjakhar': ('Dr. Nishant Jakhar', 'faculty', 'Associate Professor', 'Data Science', 'nishant.engineering@sanskaramuniversity.ac.in', 3),
            'prince': ('Dr. Prince', 'faculty', 'Assistant Professor', 'Computer Science & Engineering', 'prince.engineering@sanskaramuniversity.ac.in', 4),
            'sarita': ('Dr. Sarita', 'faculty', 'Assistant Professor', 'Electronics & Communication', 'sarita.engineering@sanskaramuniversity.ac.in', 5),
            'yatinchopra': ('Mr. Yatin Chopra', 'faculty', 'Assistant Professor', 'Software Engineering', 'yatin.engineering@sanskaramuniversity.ac.in', 6),
            'rajivtiwari': ('Mr. Rajiv Tiwari', 'faculty', 'Assistant Professor', 'Computer Science & Engineering', 'rajiv.engineering@sanskaramuniversity.ac.in', 7),
            'ravindra': ('Mr. Ravindra', 'faculty', 'Assistant Professor', 'Mechanical Engineering', 'ravindra.engineering@sanskaramuniversity.ac.in', 8),
            'soniya': ('Ms. Soniya', 'faculty', 'Assistant Professor', 'Physics', 'soniya.engineering@sanskaramuniversity.ac.in', 9),
            'rinku': ('Ms. Rinku', 'faculty', 'Assistant Professor', 'Mathematics', 'rinku.engineering@sanskaramuniversity.ac.in', 10),
            'vicky': ('Mr. Vicky', 'faculty', 'Asst. Professor', 'Cloud Computing', 'vicky.engineering@sanskaramuniversity.ac.in', 11),
            'anil': ('Mr. Anil', 'faculty', 'Asst. Professor', 'Electrical Engineering', 'anil.engineering@sanskaramuniversity.ac.in', 12),
            'sarveshkaushik': ('Mr. Sarvesh Kaushik', 'faculty', 'Asst. Professor', 'Computer Networks', 'sarvesh.engineering@sanskaramuniversity.ac.in', 13),
            'padminikatare': ('Ms. Padmini Katare', 'faculty', 'Asst. Professor', 'Cyber Security', 'padmini.engineering@sanskaramuniversity.ac.in', 14),
        }
        if faculty_dir.exists():
            for file_path in sorted(faculty_dir.iterdir()):
                if file_path.is_file() and file_path.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp'):
                    key = file_path.stem.lower()
                    name, role, desig, spec, email, order = faculty_meta.get(
                        key,
                        (f'Prof. {file_path.stem.title()}', 'faculty', 'Assistant Professor', 'Engineering', '', 20),
                    )
                    rel = self.copy_to_media(file_path, f'faculty/{file_path.name}')
                    FacultyMember.objects.update_or_create(
                        slug=slugify(name),
                        defaults={
                            'name': name,
                            'role_type': role,
                            'designation': desig,
                            'specialization': spec,
                            'email': email,
                            'photo': rel,
                            'display_order': order,
                        },
                    )

        # 5. Academics: Programs, Branches & Sample Documents
        btech, _ = Program.objects.get_or_create(
            name='B.Tech',
            defaults={'level': 'ug', 'duration': '4 Years', 'description': 'Bachelor of Technology across core & emerging engineering disciplines.', 'display_order': 1},
        )
        bca, _ = Program.objects.get_or_create(
            name='BCA',
            defaults={'level': 'ug', 'duration': '3 Years', 'description': 'Bachelor of Computer Applications focused on software & web technologies.', 'display_order': 2},
        )
        mca, _ = Program.objects.get_or_create(
            name='MCA',
            defaults={'level': 'pg', 'duration': '2 Years', 'description': 'Master of Computer Applications for advanced computing careers.', 'display_order': 3},
        )
        mtech, _ = Program.objects.get_or_create(
            name='M.Tech',
            defaults={'level': 'pg', 'duration': '2 Years', 'description': 'Master of Technology for specialized research and engineering leadership.', 'display_order': 4},
        )

        cse_branch, _ = Branch.objects.get_or_create(program=btech, name='CSE', defaults={'code': 'CSE', 'display_order': 1})
        Branch.objects.get_or_create(program=btech, name='AI / ML', defaults={'code': 'AIML', 'display_order': 2})
        Branch.objects.get_or_create(program=btech, name='Cyber Security', defaults={'code': 'CS', 'display_order': 3})
        Branch.objects.get_or_create(program=bca, name='Computer Applications', defaults={'code': 'BCA', 'display_order': 1})
        Branch.objects.get_or_create(program=mca, name='Computer Applications', defaults={'code': 'MCA', 'display_order': 1})
        Branch.objects.get_or_create(program=mtech, name='Computer Science', defaults={'code': 'MTCS', 'display_order': 1})

        sample_subjects = [
            ('Data Structures & Algorithms', 'CS-101', 1),
            ('Digital Logic Design', 'EC-102', 1),
            ('Computer Organization & Architecture', 'CS-103', 1),
            ('Engineering Mathematics I', 'MA-101', 1),
            ('Engineering Physics', 'PH-101', 1),
        ]
        for title, code, sem in sample_subjects:
            AcademicDocument.objects.get_or_create(
                doc_type='syllabus',
                title=title,
                defaults={'subject_code': code, 'program': btech, 'branch': cse_branch, 'semester': sem, 'academic_year': '2025-26'},
            )
            AcademicDocument.objects.get_or_create(
                doc_type='pyq',
                title=title,
                defaults={'subject_code': code, 'program': btech, 'branch': cse_branch, 'semester': sem, 'academic_year': '2025'},
            )

        AcademicDocument.objects.get_or_create(
            doc_type='calendar',
            title='Academic Calendar 2025–26',
            defaults={'academic_year': '2025-26'},
        )
        AcademicDocument.objects.get_or_create(
            doc_type='rules',
            title='SOET Academic Rules & Examination Regulations',
            defaults={'academic_year': '2025-26'},
        )

        # 6. Notices
        notices = [
            ('Notice for Mid Sem Exam', 'examination', date(2026, 4, 12), 'Mid-semester examination schedule and seating guidelines for SOET students.', True),
            ('Workshop on AI / ML', 'academic', date(2026, 3, 20), 'Hands-on workshop on Applied Machine Learning & Generative AI in the Microsoft Lab.', False),
            ('Holiday Notice', 'administration', date(2026, 9, 30), 'University campus holiday announcement as per academic calendar.', False),
            ('Department Meeting Notice', 'administration', date(2026, 10, 1), 'Faculty & coordinators review meeting in the SOET Conference Room.', False),
        ]
        for title, cat, pdate, summary, pinned in notices:
            Notice.objects.get_or_create(
                title=title,
                defaults={'category': cat, 'published_date': pdate, 'summary': summary, 'is_pinned': pinned},
            )

        # 7. Events & Galleries
        events_dir = base_dir / 'EVENTImages'
        event_defs = [
            ('Freshers 2026', 'function', date(2026, 10, 25), '10:00 AM', 'University Auditorium', True, 'Freshers 2026.jpeg', None),
            ('International Conference on Emerging Technologies', 'workshop', date(2026, 11, 12), '9:30 AM', 'Main Auditorium', True, 'InternationalConference.jpeg', None),
            ('Logo Lochan Design Competition', 'competition', date(2026, 12, 24), '11:00 AM', 'SOET Seminar Hall', False, None, 'Logo Lochan'),
            ('FreeFire E-Sports Tournament', 'competition', date(2026, 10, 23), '11:30 AM', 'SOET Activity Center', False, None, 'FreeFire Tournament'),
            ('Institution Innovation Council (IIC) Session', 'workshop', date(2026, 12, 25), '2:00 PM', 'Innovation Hall', False, None, 'Innovation Council'),
            ("Engineer's Day Celebration", 'function', date(2026, 9, 15), '10:00 AM', 'SOET Block', False, None, 'Engeneers Day'),
            ('ISRO Educational Visit & Seminar', 'report', date(2026, 12, 24), '9:00 AM', 'ISRO Outreach / SOET', False, None, 'ISRO'),
        ]
        for title, cat, edate, etime, venue, upcoming, single_file, folder_name in event_defs:
            cover_rel = ''
            gallery_files = []
            if single_file and (events_dir / single_file).exists():
                cover_rel = self.copy_to_media(events_dir / single_file, f'events/covers/{single_file}')
            elif folder_name and (events_dir / folder_name).exists():
                folder_path = events_dir / folder_name
                imgs = sorted([p for p in folder_path.iterdir() if p.is_file() and p.suffix.lower() in ('.jpg', '.jpeg', '.png', '.webp')])
                if imgs:
                    safe_folder = slugify(folder_name)
                    cover_rel = self.copy_to_media(imgs[0], f'events/covers/{safe_folder}_{imgs[0].name}')
                    for idx, img_p in enumerate(imgs[:8], start=1):
                        g_rel = self.copy_to_media(img_p, f'events/gallery/{safe_folder}/{img_p.name}')
                        gallery_files.append((g_rel, idx))

            ev, created = Event.objects.get_or_create(
                slug=slugify(title),
                defaults={
                    'title': title,
                    'category': cat,
                    'event_date': edate,
                    'event_time': etime,
                    'venue': venue,
                    'summary': f'{title} organized by the School of Engineering & Technology, Sanskaram University.',
                    'details': f'Full report and highlights from {title} held at {venue}.',
                    'cover_image': cover_rel,
                    'is_upcoming': upcoming,
                },
            )
            if created and gallery_files:
                for g_rel, order in gallery_files:
                    EventImage.objects.create(event=ev, image=g_rel, display_order=order)

        # 8. Committees & SOET Tech Raftaar
        committees_data = [
            ('Academic Committee', False, 'Oversees curriculum delivery, academic quality, and student mentoring.', 'Submit academic concerns in writing or via email to the Academic Coordinator.', 'academic.soet@sanskaramuniversity.ac.in', 1),
            ('Examination Committee', False, 'Coordinates internal assessments, end-semester exams, and result redressal.', 'Contact the Examination Cell within 7 days of result declaration with roll number details.', 'exam.soet@sanskaramuniversity.ac.in', 2),
            ('Anti-Ragging Committee', False, 'Ensures a 100% ragging-free, safe, and welcoming campus environment.', 'Report any incident immediately via the 24x7 helpline or email to the Anti-Ragging Cell.', 'antiragging@sanskaramuniversity.ac.in', 3),
            ('Sexual Harassment Prevention Cell', False, 'Internal Complaints Committee ensuring dignity, safety, and equal opportunity.', 'Confidential grievances can be submitted directly to the Presiding Officer via email or in person.', 'icc@sanskaramuniversity.ac.in', 4),
            ('Women Cell', False, 'Promotes women empowerment, leadership workshops, and campus well-being.', 'Reach out to the Women Cell Coordinator for support, counseling, or event proposals.', 'womencell@sanskaramuniversity.ac.in', 5),
            ('Minority Cell', False, 'Supports students from minority communities with scholarships and academic guidance.', 'Contact the Minority Cell Coordinator during office hours for assistance.', 'minoritycell@sanskaramuniversity.ac.in', 6),
            ('SOET Tech Raftaar', True, 'Official student technical club driving hackathons, robotics, and software innovation.', 'Interested students can contact the Tech Raftaar Co-ordinators to join project teams.', 'techraftaar@sanskaramuniversity.ac.in', 7),
        ]
        for name, is_team, purpose, grievance, email, order in committees_data:
            comm, created = Committee.objects.get_or_create(
                slug=slugify(name),
                defaults={
                    'name': name,
                    'is_special_team': is_team,
                    'purpose_and_responsibilities': purpose,
                    'grievance_process': grievance,
                    'contact_email': email,
                    'contact_phone': '+91 1251-200000',
                    'display_order': order,
                },
            )
            if created:
                CommitteeMember.objects.create(committee=comm, name='Dr. Ganesh Kumar Dixit', role='Coordinator', designation='Dean, SOET', display_order=1)
                CommitteeMember.objects.create(committee=comm, name='Prof. Rajiv Tiwari', role='Member', designation='HOD, SOET', display_order=2)
                CommitteeMember.objects.create(committee=comm, name='Prof. Yashpal Yadav', role='Member', designation='Assistant Professor', display_order=3)
                if is_team:
                    TeamProject.objects.create(
                        committee=comm,
                        title='Smart Campus Navigation & Notice Portal',
                        year='2026',
                        description='Student-built web platform for SOET academic resources and events.',
                        display_order=1,
                    )
                    TeamAchievement.objects.create(
                        committee=comm,
                        title='Smart India Hackathon — Regional Finalists',
                        year='2026',
                        description='SOET student team recognized for innovative software prototype.',
                        display_order=1,
                    )

        self.stdout.write(self.style.SUCCESS('Successfully seeded SOET initial data and media assets!'))
