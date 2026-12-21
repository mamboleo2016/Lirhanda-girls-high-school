#!/usr/bin/env python3
"""Builds the static pages of the Lirhanda Girls High School website.

Run from the repository root:   python3 tools/build_site.py
Edit the data and page text below, run the script, then commit the generated
.html files. The shared header, footer and navigation are written once here.
"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = lambda s: html.escape(s, quote=True)

SITE = "Lirhanda Girls High School"
PHONES = [("0718 029 689", "+254718029689"), ("0713 611 801", "+254713611801")]
EMAIL = "lirhandagirlshighschool@yahoo.com"
EMAIL_ALT = "lirhandagirlshighschool@gmail.com"
MAPS = "https://www.google.com/maps/search/?api=1&query=Lirhanda+Girls+High+School+Shinyalu"

NAV = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("academics.html", "Academics"),
    ("staff.html", "Staff"),
    ("students.html", "Student leaders"),
    ("contact.html", "Contact"),
]

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
           "%3Crect width='32' height='32' rx='16' fill='%233B1F0A'/%3E%3Ctext x='16' y='20.5' "
           "font-size='11' font-family='sans-serif' font-weight='700' text-anchor='middle' "
           "fill='%23C8902A'%3ELGH%3C/text%3E%3C/svg%3E")

# ---------------------------------------------------------------- data
# (name, role, group, subjects, note)
STAFF = [
    ("Mrs. Jayne Velma Ndengu", "Principal", "admin", ["Geography", "CRE"],
     "Chief Principal and Secretary to the Board of Management. Leads the school's academic and administrative programme."),
    ("Ms. Rosewitha Imbenzi", "Deputy Principal", "admin", ["English", "Literature"],
     "Supports the Principal in running the school and coordinating staff and learner welfare."),
    ("Mr. Alfred Opatah", "Senior Teacher", "admin", ["Physics", "Chemistry"],
     "Coordinates timetabling and mentors teaching staff."),
    ("Mr. Joseph Agoi", "Director of Studies", "admin", ["Mathematics", "Chemistry"],
     "Oversees the academic programme and curriculum delivery."),
    ("Mr. Aseri Dickson", "Examinations Officer", "admin", ["English", "Literature"],
     "Manages internal and national examinations. Patron of the Drama Club."),
    ("Madam Emmah Musungu", "Head of Department, Languages", "languages", ["English", "Literature"],
     "Leads the Languages department."),
    ("Ms. Truphena Okello", "Teacher", "languages", ["Kiswahili", "CRE"], ""),
    ("Madam Linda Shikanga", "Teacher and Music Patron", "languages", ["Music", "Kiswahili"],
     "Leads the school's music programme."),
    ("Mr. Mulindi", "Head of Department, Humanities", "humanities", ["History", "Kiswahili"],
     "Leads the Humanities department."),
    ("Ms. Grace Okanga", "Teacher", "humanities", ["History", "Kiswahili"], ""),
    ("Madam Harriet Hungulu", "Teacher and Scouts Patron", "humanities", ["Geography", "Kiswahili"],
     "Leads the Scouts programme."),
    ("Madam Jemimah Were", "Teacher, Environment and Pastoral Programmes", "humanities", ["CRE", "History"],
     "Leads environmental and pastoral programmes."),
    ("Mr. Martin Muchesia", "Head of Department, Sciences", "sciences", ["Biology", "Chemistry"],
     "Leads the Sciences department."),
    ("Mr. Francis Muhonje", "Teacher", "sciences", ["Biology", "Chemistry"], ""),
    ("Ms. Christabel Amagove", "Teacher", "sciences", ["Agriculture", "Biology"], ""),
    ("Mrs. Praxedes Acheha", "Boarding Mistress", "sciences", ["Agriculture", "Home Science"],
     "Oversees boarding welfare and discipline."),
    ("Mr. Stephen Okumu", "Head of Department, Mathematics", "mathematics", ["Mathematics", "Business Studies"],
     "Leads the Mathematics department."),
    ("Mr. Clyton Ambani", "Head of Department, Technicals and ICT", "technicals", ["French", "History"],
     "Leads the Technicals and ICT department."),
    ("Mr. Austine Khayimba", "Teacher", "technicals", ["Computer Studies", "Mathematics"],
     "Manages the school's ICT systems and this website."),
    ("Madam Hellen", "Teacher", "technicals", ["Art and Design"], ""),
]
STAFF_GROUPS = [("all", "All staff"), ("admin", "Administration"), ("languages", "Languages"),
                ("humanities", "Humanities"), ("sciences", "Sciences"), ("mathematics", "Mathematics"),
                ("technicals", "Technicals and ICT")]

# (name, role, group, stream, note)
STUDENTS = [
    ("Mitchell Khasandi", "Head Student", "executive", "3R",
     "Leads the Students' Council and represents the student body in school governance."),
    ("Joan Mary", "Deputy Head Captain", "executive", "3G",
     "Supports the Head Student and builds unity between the senior school and Grade 10."),
    ("Rosebella Ingato", "Deputy Head Captain", "executive", "10B",
     "Represents the Grade 10 cohort and bridges the two curricula in the school."),
    ("Jacinta Khakasa", "Secretary General", "executive", "10R",
     "Keeps the records of Students' Council meetings and follows up on resolutions."),
    ("Lavender Odundo", "Overall Boarding Captain", "executive", "3R",
     "Oversees boarding life across all dormitories."),
    ("Mitchelle Khasiala", "Overall Tuition Captain", "executive", "3R",
     "Coordinates prep time, library use and study discipline."),
    ("Shirleen Minayo", "Dining Hall Captain", "captains", "3R",
     "Keeps order and hygiene in the dining hall and raises student feedback with the kitchen."),
    ("Ann Awinja", "Dining Hall Captain", "captains", "10R",
     "Co-captain of the dining hall, ensuring fair service at mealtimes."),
    ("Faith Luseka", "Academic Captain", "captains", "10B",
     "Promotes academic excellence and organises peer study groups."),
    ("Mitchelle Indasi", "Day Scholars Captain", "captains", "10G",
     "Represents the interests and welfare of day scholars."),
    ("Valary Buchera", "Games Captain", "captains", "3R",
     "Leads sports and games and coordinates school teams."),
    ("Brilliant Regina", "Environmental Captain", "captains", "10B",
     "Leads clean-up days, tree planting and conservation activities."),
    ("Joy Lidala", "Technical Rooms Captain", "captains", "3R",
     "Looks after the computer lab and technical rooms."),
    ("Eucharist Shiboko", "Science Laboratories Captain", "captains", "3G",
     "Keeps the science laboratories safe, tidy and well organised."),
    ("Brainer Masitsa", "Library Captain", "captains", "10R",
     "Promotes a reading culture and keeps order in the library."),
    ("Novel Anyula", "Welfare and Sickbay Captain", "captains", "3G",
     "Speaks up for student health and welfare and liaises with the sickbay."),
    ("Mitchell Achitsa", "Christian Union Captain", "captains", "10G",
     "Leads devotions, fellowship and spiritual growth activities."),
    ("Faith Pendo", "Electricity, Water and Furniture Captain", "captains", "10R",
     "Promotes careful use of school utilities and furniture and reports faults."),
    ("Whitney Mimo", "Clubs and Societies Captain", "captains", "3R",
     "Coordinates student clubs and societies."),
    ("Viona Lwindi", "Time Keeper", "captains", "10R",
     "Keeps the school day on schedule and promotes punctuality."),
    ("Triza Achieng", "Dorm Captain, Kizito", "dorm", "10B", "Looks after order, cleanliness and welfare in Kizito dormitory."),
    ("Redempta Shilwatso", "Dorm Captain, Lumwaji B", "dorm", "3R", "Keeps discipline and a good living environment in Lumwaji B."),
    ("Purity Ayiera", "Dorm Captain, Kisuza", "dorm", "3G", "Leads Kisuza dormitory and keeps it clean and safe."),
    ("Patience Chemtai", "Dorm Captain, Elgon", "dorm", "3R", "Promotes harmony and good conduct in Elgon dormitory."),
    ("Lucky Chebet", "Dorm Captain, Kilimanjaro", "dorm", "3R", "Responsible for order and welfare in Kilimanjaro dormitory."),
    ("Shirleen Chimoli", "Dorm Captain, Lumwaji A", "dorm", "3G", "Leads Lumwaji A with a focus on cleanliness and peer support."),
    ("Linda Omusula", "Dorm Captain, Longonot", "dorm", "3G", "Keeps Longonot dormitory safe and welcoming."),
    ("Sylvia Iminza", "Class Secretary", "class", "10B", "Voices the concerns of Grade 10 Blue and coordinates class activities."),
    ("Esther Ojode", "Class Secretary", "class", "10G", "Links Grade 10 Green with class teachers and the Students' Council."),
    ("Blessed Ichela", "Class Secretary", "class", "10R", "Represents Grade 10 Red and helps keep class records."),
    ("Faith Bahati", "Class Secretary", "class", "3R", "Represents Form 3 Red in the Students' Council."),
    ("Sharon Khamali", "Class Secretary", "class", "3G", "Represents Form 3 Green in the Students' Council."),
    ("Barbra Alivitsa", "Class Secretary", "class", "4G", "Represents Form 4 Green in their final year."),
    ("Melvin Khamati", "Class Secretary", "class", "4R", "Represents Form 4 Red in their final year."),
]
STUDENT_GROUPS = [("all", "All leaders"), ("executive", "Executive"), ("captains", "Captains"),
                  ("dorm", "Dorm captains"), ("class", "Class secretaries")]

PRINCIPALS = [
    ("Mrs. Robai Andega", "1969 – 1970"), ("Mrs. Evelyn Green", "1970"),
    ("Mrs. Margaret Barsham", "1971"), ("Miss Marriam K. Baker", "1972"),
    ("Mrs. Fanice Kisuza", "1973 – 1984"), ("Miss Rita Weche", "1984 – 1991"),
    ("Mrs. Hilmara Shivachi", "1992"), ("Mrs. Beatrice G. Agala", "1993 – 2000"),
    ("Mrs. Mary A. Rapando", "2000 – 2006"), ("Mrs. Phanice S. Oyatsi", "2006 – 2015"),
    ("Ms. Linda M. M. Zalo", "2015 – 2023"), ("C.P. Janet Otieno", "2023 – 2025"),
    ("Mrs. Jayne Velma Ndengu", "2025 – Present"),
]

KCSE = [("2007", 4.2), ("2008", 4.6), ("2009", 4.5), ("2010", 4.3), ("2011", 4.8),
        ("2012", 4.9), ("2013", 5.5), ("2014", 5.4), ("2015", 6.1)]

KCSE_SUBJECTS = ["Mathematics", "English", "Kiswahili", "Biology", "Chemistry", "Physics", "Geography",
                 "History and Government", "Christian Religious Education", "Agriculture", "Home Science",
                 "Computer Studies", "Business Studies", "Art and Design", "French", "Music"]
CBC_AREAS = ["Languages and Literature", "Social Studies", "Pure Sciences", "Applied Sciences", "Computer Science",
             "Mathematics", "Business and Entrepreneurship", "Creative Arts and Sports", "Religious Education",
             "Agriculture and Nutrition", "Technical and Engineering", "Health Sciences"]

DEPARTMENTS = [
    ("Languages", "Madam Emmah Musungu", "languages"),
    ("Humanities", "Mr. Mulindi", "humanities"),
    ("Sciences", "Mr. Martin Muchesia", "sciences"),
    ("Mathematics", "Mr. Stephen Okumu", "mathematics"),
    ("Technicals and ICT", "Mr. Clyton Ambani", "technicals"),
]

COCURRICULAR = [
    ("Scouts", "Madam Harriet Hungulu", "Leadership, discipline and community service."),
    ("Drama Club", "Mr. Aseri Dickson", "Performance, storytelling and stagecraft."),
    ("Music", "Madam Linda Shikanga", "Choral music, instruments and music festivals."),
    ("Christian Union", "Madam Grace", "Fellowship, spiritual growth and service."),
    ("Environment and Pastoral", "Madam Jemimah Were", "Conservation, gardening and pastoral welfare."),
]

VALUES = [("L", "Liberty", "Professionalism in all we do"), ("I", "Industriousness", "Discipline and hard work"),
          ("R", "Responsibility", "Excellence in service"), ("H", "Humility", "Respect for all"),
          ("A", "Accountability", "Transparency in conduct"), ("N", "Nobility", "Dignity of purpose"),
          ("D", "Dignity", "Tranquillity and calm"), ("A", "Action", "Orderliness and spirituality")]

FACILITIES = [
    ("Land", "8.37 hectares", "About 25 acres in Shinyalu"),
    ("Classrooms", "15", "11 permanent, 4 semi-permanent"),
    ("Laboratories", "4", "3 science laboratories and a computer laboratory"),
    ("Library", "Seats 60", "Story, course, revision and supplementary books"),
    ("Dormitories", "8", "Boarding capacity of 500"),
    ("Sports", "4 games", "Hockey, volleyball, soccer and netball"),
    ("Staff housing", "12 houses", "11 for teachers and 1 for the librarian"),
    ("Security", "Fenced compound", "CCTV cameras and lightning arrestors"),
    ("Transport", "51-seater bus", "School bus for trips and activities"),
    ("Power and water", "Mains and solar", "2 boreholes, 8 water tanks and river pumping"),
    ("School farm", "Income generating", "Vegetables, maize, fodder and cattle; produce supplies the kitchen"),
    ("Sick bay", "Nurse on duty", "Managed by a community nurse"),
]

TIMELINE = [
    ("1913", "Lirhanda School founded",
     "Opened as the first Friends (Quaker) primary boarding school in Kenya, headed by Miss Roxie Reeves.", False),
    ("1962", "Transfer to Kaimosi",
     "The school moved to Kaimosi and became Kaimosi Girls Boarding School.", False),
    ("1963", "Return to Lirhanda",
     "Lirhanda Church elders decided to bring the school back to Lirhanda.", False),
    ("1964", "Intermediate school",
     "Miss Peal Nancy Spoon re-opened the school as an intermediate school, supported by missionaries including "
     "Edgar T. Hole (Khavele), Roxies Reeves, Rakama, Arthur B. Chilson (Shikanga) and Parker N. Fred (Vuledi).", False),
    ("1969", "Girls' secondary school",
     "Lirhanda Girls' Secondary School started under Mrs. Robai Andega, the chapter that continues today.", True),
]

NEWS = [
    ("Milestone", "The last 8-4-4 class",
     "Learners joining Form 4 in 2027 will sit the final KCSE examination as Kenya completes its move to the Competency "
     "Based Curriculum.", "2027"),
    ("Admissions", "Joining Lirhanda Girls",
     "Learners join the school through the national placement process. Parents and guardians with questions can "
     "contact the school office.", "Ongoing"),
]


# ---------------------------------------------------------------- helpers
def initials(name):
    parts = re.sub(r"^(Mr|Mrs|Ms|Madam|Dr)\.?\s+", "", name).split()
    return (parts[0][0] + (parts[-1][0] if len(parts) > 1 else "")).upper()


def stream_label(code):
    if code.startswith("10"):
        return "Grade " + code
    return "Form " + code


def person(name, role, tags, note="", group=None):
    attr = ' data-group="%s"' % E(group) if group else ""
    note_html = '<p class="note">%s</p>' % E(note) if note else ""
    tag_html = "".join('<li class="tag">%s</li>' % E(t) for t in tags)
    tags_ul = '<ul class="tags">%s</ul>' % tag_html if tags else ""
    return ('<li class="person"%s><div class="avatar" aria-hidden="true">%s</div><div><h3>%s</h3>'
            '<p class="role">%s</p>%s%s</div></li>') % (attr, initials(name), E(name), E(role), note_html, tags_ul)


def staff_card(row, grouped=True):
    name, role, group, subjects, note = row
    return person(name, role, subjects, note, group if grouped else None)


def staff_by_name(fragment):
    return next(r for r in STAFF if fragment in r[0])


def chips(groups, target, count, label):
    buttons = "".join('<button class="chip" type="button" data-filter="%s" aria-pressed="%s">%s</button>'
                      % (k, "true" if i == 0 else "false", E(v)) for i, (k, v) in enumerate(groups))
    return ('<div class="chips-bar"><div class="wrap"><div class="chips" role="group" aria-label="%s" '
            'data-filter-group data-target="%s" data-count="%s">%s</div></div></div>'
            % (E(label), target, count, buttons))


def sec_head(kicker, title, lead=""):
    lead_html = '<p class="lead">%s</p>' % lead if lead else ""
    return '<div class="sec-head"><p class="kicker">%s</p><h2>%s</h2>%s</div>' % (E(kicker), E(title), lead_html)


def phone_link(p):
    return '<a href="tel:%s">%s</a>' % (p[1], p[0])


def layout(fname, title, desc, hero, body, head_extra=""):
    nav = "".join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == fname else "", E(t))
                  for h, t in NAV)
    foot_links = "".join('<li><a href="%s">%s</a></li>' % (h, E(t)) for h, t in NAV)
    page_title = SITE if fname == "index.html" else "%s | %s" % (title, SITE)
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%(page_title)s</title>%(head_extra)s
<meta name="description" content="%(desc)s">
<meta name="theme-color" content="#3B1F0A">
<link rel="icon" href="%(favicon)s">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="index.html" aria-label="%(site)s, home">
      <span class="crest" aria-hidden="true">LGH</span>
      <span class="brand-name"><strong>Lirhanda Girls</strong><span>High School, Shinyalu</span></span>
    </a>
    <button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="nav">
      <span class="bars" aria-hidden="true"><i></i><i></i><i></i></span><span class="label">Menu</span>
    </button>
    <nav class="nav" id="nav" aria-label="Main"><ul>%(nav)s</ul></nav>
  </div>
</header>
<main id="main">
%(hero)s
%(body)s
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot">
      <div>
        <h2>%(site)s</h2>
        <p>A Friends (Quakers) sponsored girls' boarding school in Shinyalu, Kakamega County, Kenya.</p>
        <p class="motto">Nothing But The Best</p>
      </div>
      <div><h2>Pages</h2><ul>%(foot_links)s</ul></div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="%(maps)s" target="_blank" rel="noopener">Shinyalu, Kakamega County</a></li>
          <li><span>P.O. Box 87-50100, Kakamega</span></li>
          <li>%(p1)s</li>
          <li>%(p2)s</li>
          <li><a href="mailto:%(email)s">%(email)s</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-bottom">
      <span>&copy; <span id="year">2026</span> %(site)s. KNEC code 37616002.</span>
      <span>Friends (Quakers) sponsored</span>
    </div>
  </div>
</footer>
<script src="assets/app.js"></script>
</body>
</html>
""" % dict(page_title=E(page_title), head_extra=head_extra, desc=E(desc), favicon=FAVICON, site=SITE, nav=nav,
           hero=hero, body=body, foot_links=foot_links, maps=MAPS, p1=phone_link(PHONES[0]),
           p2=phone_link(PHONES[1]), email=EMAIL)


def page_head(title, lead, crumb, note=""):
    note_html = '<p class="note">%s</p>' % E(note) if note else ""
    return ('<section class="page-head"><div class="wrap"><p class="crumb"><a href="index.html">Home</a> / %s</p>'
            '<h1>%s</h1><p>%s</p>%s</div></section>') % (E(crumb), E(title), E(lead), note_html)


# ---------------------------------------------------------------- pages
def build_index():
    hero = """<section class="hero"><div class="wrap">
  <p class="eyebrow">Shinyalu, Kakamega County &middot; Founded 1913</p>
  <h1>Nurturing <em>excellence</em> in every girl</h1>
  <p>A Friends (Quakers) sponsored girls' boarding school with more than a century of history. Our motto is Nothing But The Best.</p>
  <div class="actions"><a class="btn btn-gold" href="about.html">Explore the school</a><a class="btn btn-ghost" href="contact.html">Contact us</a></div>
</div></section>
<div class="stats"><div class="wrap">
  <div class="stat"><b>259</b><span>Students</span></div>
  <div class="stat"><b>7</b><span>Streams</span></div>
  <div class="stat"><b>20</b><span>Teachers</span></div>
  <div class="stat"><b>1913</b><span>Year founded</span></div>
</div></div>"""

    tiles = [("about.html", "About the school", "History, values and facilities"),
             ("academics.html", "Academics", "Departments, subjects and KCSE results"),
             ("staff.html", "Our staff", "Teachers and the subjects they teach"),
             ("students.html", "Student leaders", "The 2026/2027 Students' Council"),
             ("contact.html", "Contact", "Phone, email and directions")]
    tiles_html = "".join('<a class="tile" href="%s"><span><strong>%s</strong><span class="d">%s</span></span>'
                         '<span class="arrow" aria-hidden="true">&rarr;</span></a>' % t for t in tiles)

    leaders = [staff_card(staff_by_name("Ndengu"), False), staff_card(staff_by_name("Imbenzi"), False),
               staff_card(staff_by_name("Acheha"), False),
               person("Mitchell Khasandi", "Head Student", ["Form 3R"], "Leads the 2026/2027 Students' Council.")]

    news = "".join('<article class="card"><p class="meta">%s</p><h3>%s</h3><p>%s</p><p class="small">%s</p></article>'
                   % (E(a), E(b), E(c), E(d)) for a, b, c, d in NEWS)

    body = """<section class="section"><div class="wrap">
  %(h1)s
  <div class="grid c3">%(tiles)s</div>
</div></section>
<section class="section alt"><div class="wrap">
  %(h2)s
  <div class="grid c3">
    <div class="card"><h3>Two curricula</h3><p>Form 3 and Form 4 follow the 8-4-4 KCSE programme while Grade 10 follows the Competency Based Curriculum.</p></div>
    <div class="card"><h3>Boarding school</h3><p>Eight dormitories with a capacity of 500, a sick bay, sports grounds and a school farm.</p></div>
    <div class="card"><h3>Labs and ICT</h3><p>Three science laboratories and a computer laboratory for practical learning.</p></div>
  </div>
  <a class="more" href="about.html">Read our history &rarr;</a>
</div></section>
<section class="section"><div class="wrap">
  %(h3)s
  <ul class="people">%(leaders)s</ul>
  <a class="more" href="staff.html">Meet all staff &rarr;</a>
</div></section>
<section class="section alt" id="news"><div class="wrap">
  %(h4)s
  <div class="grid c2">%(news)s</div>
</div></section>
<section class="band"><div class="wrap">
  <p class="eyebrow">Get in touch</p>
  <h2>Questions about the school?</h2>
  <p>Call the school office or send us a message. We welcome enquiries from parents, guardians and partners.</p>
  <div class="actions" style="margin-top:20px"><a class="btn btn-gold" href="tel:%(tel)s">Call %(phone)s</a><a class="btn btn-ghost" href="contact.html">All contact details</a></div>
</div></section>""" % dict(
        h1=sec_head("Explore", "Find your way around"), tiles=tiles_html,
        h2=sec_head("Our school", "More than a century of learning",
                    "Lirhanda began in 1913 as the first Friends (Quaker) primary boarding school in Kenya. The girls' "
                    "secondary school opened in 1969 and today serves 259 learners across Form 3, Form 4 and Grade 10."),
        h3=sec_head("Leadership", "People who lead the school"), leaders="".join(leaders),
        h4=sec_head("News", "Latest from Lirhanda Girls"), news=news, tel=PHONES[0][1], phone=PHONES[0][0])

    meta = ('\n<meta name="claude:search" content="Home page of a multi-page school website for a girls\' boarding '
            'high school. It shows key school figures, tiles linking to the About, Academics, Staff, Student leaders '
            'and Contact pages, the main school leaders, short news items and tap-to-call contact buttons. Brown and '
            'cream design with a sticky menu, written to read well on phones. Also called a school profile site.">')
    return layout("index.html", "Home", "Lirhanda Girls High School in Shinyalu, Kakamega County: a Friends (Quakers) "
                  "sponsored girls' boarding school founded in 1913.", hero, body, meta)


def build_about():
    values = "".join('<div class="value"><b>%s</b><div><strong>%s</strong><span>%s</span></div></div>'
                     % (a, E(b), E(c)) for a, b, c in VALUES)
    timeline = "".join('<li%s><span class="yr">%s</span><h3>%s</h3><p>%s</p></li>'
                       % (' class="now"' if now else "", y, E(t), E(d)) for y, t, d, now in TIMELINE)
    facts = "".join('<div class="fact"><dt>%s</dt><dd>%s<small>%s</small></dd></div>' % (E(a), E(b), E(c))
                    for a, b, c in FACILITIES)
    admin = "".join(staff_card(r, False) for r in STAFF if r[2] == "admin") + staff_card(staff_by_name("Acheha"), False)
    principals = "".join('<tr%s><td>%s</td><td>%s</td></tr>' % (' class="hl"' if t.endswith("Present") else "", E(n), E(t))
                         for n, t in PRINCIPALS)
    body = """<section class="section"><div class="wrap">
  %(h1)s
  <div class="grid c3">
    <div class="card accent"><h3>Vision</h3><p>To be a leading institution that produces a quality girl who can fit in the dynamic society.</p></div>
    <div class="card accent"><h3>Mission</h3><p>To mould an intellectual student who can fit in the dynamic society, be morally and emotionally balanced.</p></div>
    <div class="card accent"><h3>Quality policy</h3><p>We are committed to improving service delivery to mould a quality girl intellectually and to realise the goals of the National Education Sector Plan and Vision 2030.</p></div>
  </div>
  <h3 class="sub">Core values</h3>
  <p class="small" style="margin:0 0 14px">The LIRHANDA values.</p>
  <div class="grid c4">%(values)s</div>
</div></section>
<section class="section alt"><div class="wrap">
  %(h2)s
  <ol class="timeline">%(timeline)s</ol>
</div></section>
<section class="band"><div class="wrap">
  <p class="eyebrow">Sponsor</p>
  <h2>Rooted in Quaker values</h2>
  <p>Lirhanda Girls High School is sponsored by the Friends Church (Quakers), a community known for its commitment to peace, integrity, equality and simplicity. These values shape our school culture and pastoral care, supported by the school chaplain and the Christian Union.</p>
</div></section>
<section class="section"><div class="wrap">
  %(h3)s
  <dl class="facts grid c3">%(facts)s</dl>
</div></section>
<section class="section alt"><div class="wrap">
  %(h4)s
  <ul class="people">%(admin)s</ul>
  <a class="more" href="staff.html">See all staff &rarr;</a>
</div></section>
<section class="section"><div class="wrap">
  %(h5)s
  <div class="table-wrap"><table class="table"><thead><tr><th scope="col">Principal</th><th scope="col">Years</th></tr></thead><tbody>%(principals)s</tbody></table></div>
</div></section>""" % dict(
        h1=sec_head("Who we are", "Vision, mission and values"),
        h2=sec_head("Our story", "A short history", "Over a century of education, faith and service."),
        h3=sec_head("Facilities", "The school at a glance", "Our compound in Shinyalu is built for boarding, learning and sport."),
        h4=sec_head("Administration", "School leadership"),
        h5=sec_head("Heritage", "Board of honour", "Since 1969, thirteen principals have led Lirhanda Girls."),
        values=values, timeline=timeline, facts=facts, admin=admin, principals=principals)
    return layout("about.html", "About", "History, vision, mission, values and facilities of Lirhanda Girls High School.",
                  page_head("About Lirhanda Girls", "History, values and facilities of a Friends (Quakers) girls' boarding school.", "About"),
                  body)


def build_academics():
    depts = "".join('<div class="card"><p class="meta">Head of department</p><h3>%s</h3><p>%s</p>'
                    '<a class="more" href="staff.html#%s">View team &rarr;</a></div>' % (E(a), E(b), c)
                    for a, b, c in DEPARTMENTS)
    kcse = "".join('<li class="pill">%s</li>' % E(s) for s in KCSE_SUBJECTS)
    cbc = "".join('<li class="pill">%s</li>' % E(s) for s in CBC_AREAS)
    rows, prev = [], None
    for year, score in KCSE:
        if prev is None:
            change = '<span class="small">First record</span>'
        else:
            d = round(score - prev, 1)
            cls = "up" if d > 0 else "down"
            sign = "+" if d > 0 else "&minus;"
            change = '<span class="%s">%s%.1f</span>' % (cls, sign, abs(d))
        best = '<span class="best">Best recorded</span>' if score == max(s for _, s in KCSE) else ""
        rows.append('<tr><td>%s</td><td><strong>%.1f</strong>%s</td><td>%s</td></tr>' % (year, score, best, change))
        prev = score
    cocur = "".join('<div class="card accent"><h3>%s</h3><p>%s</p><p class="small" style="margin-top:6px">Patron: %s</p></div>'
                    % (E(a), E(c), E(b)) for a, b, c in COCURRICULAR)
    body = """<section class="section"><div class="wrap">
  <div class="notice"><h3>Curriculum transition</h3><p>Lirhanda Girls currently runs two curricula. Form 3 and Form 4 follow the 8-4-4 KCSE programme, and the current Form 3 cohort will be among the last in Kenya to sit KCSE in 2027. Grade 10 learners follow the Competency Based Curriculum with 24 learning pathways. From 2028 the school will run on CBC alone.</p></div>
</div></section>
<section class="section"><div class="wrap" style="padding-top:0">
  %(h1)s
  <div class="grid c3">%(depts)s</div>
</div></section>
<section class="section alt"><div class="wrap">
  %(h2)s
  <ul class="pills">%(kcse)s</ul>
  <h3 class="sub">CBC learning areas, Grade 10</h3>
  <p class="small" style="margin:0 0 14px">Grade 10 learners choose from 24 pathways under the Competency Based Curriculum. The full list is available from the school office.</p>
  <ul class="pills cbc">%(cbc)s</ul>
</div></section>
<section class="section"><div class="wrap">
  %(h3)s
  <div class="table-wrap"><table class="table"><thead><tr><th scope="col">Year</th><th scope="col">Mean score</th><th scope="col">Change</th></tr></thead><tbody>%(rows)s</tbody></table></div>
  <p class="small" style="margin-top:12px">From the school's records board, 2007 to 2015. Later results will be added.</p>
</div></section>
<section class="section alt"><div class="wrap">
  %(h4)s
  <div class="grid c3">%(cocur)s</div>
</div></section>""" % dict(
        h1=sec_head("Departments", "Five academic departments", "Each department is led by a head of department."),
        h2=sec_head("Subjects", "KCSE subjects offered (8-4-4)", "Sixteen examinable subjects for Form 3 and Form 4."),
        h3=sec_head("Results", "KCSE mean score history"),
        h4=sec_head("Beyond the classroom", "Co-curricular activities",
                    "Clubs and societies that build talent, character and community spirit."),
        depts=depts, kcse=kcse, cbc=cbc, rows="".join(rows), cocur=cocur)
    return layout("academics.html", "Academics", "Departments, KCSE subjects, CBC learning areas and results at Lirhanda Girls High School.",
                  page_head("Academics", "Two curricula, five departments and a long record of improvement.", "Academics"), body)


def build_staff():
    cards = "".join(staff_card(r) for r in STAFF)
    body = (chips(STAFF_GROUPS, "peopleList", "peopleCount", "Filter staff by department") +
            '<section class="section" style="padding-top:8px"><div class="wrap"><p class="count" id="peopleCount" '
            'aria-live="polite">Showing %d of %d</p><ul class="people" id="peopleList">%s</ul></div></section>'
            % (len(STAFF), len(STAFF), cards))
    return layout("staff.html", "Our staff", "Teachers and school leaders of Lirhanda Girls High School and the subjects they teach.",
                  page_head("Our staff", "The teachers and leaders of Lirhanda Girls High School.", "Staff"), body)


def build_students():
    cards = "".join(person(n, r, [stream_label(s)], note, g) for n, r, g, s, note in STUDENTS)
    body = (chips(STUDENT_GROUPS, "peopleList", "peopleCount", "Filter student leaders") +
            '<section class="section" style="padding-top:8px"><div class="wrap"><p class="count" id="peopleCount" '
            'aria-live="polite">Showing %d of %d</p><ul class="people" id="peopleList">%s</ul></div></section>'
            % (len(STUDENTS), len(STUDENTS), cards))
    return layout("students.html", "Student leaders", "The 2026/2027 Students' Council of Lirhanda Girls High School.",
                  page_head("Student leaders", "The Students' Council 2026/2027, elected to carry the voice of their peers.",
                            "Student leaders", "Profile photos will be added in January 2027."), body)


def build_contact():
    actions = ("".join('<a class="btn btn-gold" href="tel:%s">Call %s</a>' % (p[1], p[0]) for p in PHONES) +
               '<a class="btn btn-line" href="mailto:%s">Email the school</a>' % EMAIL +
               '<a class="btn btn-line" href="%s" target="_blank" rel="noopener">Get directions</a>' % MAPS)
    body = """<section class="section"><div class="wrap">
  <div class="contact-actions">%(actions)s</div>
  <div class="contact-grid">
    <div class="card">
      <div class="row"><span class="lbl">Location</span><span class="v">Shinyalu, Kakamega County, Kenya</span></div>
      <div class="row"><span class="lbl">Postal address</span><span class="v">P.O. Box 87-50100, Kakamega</span></div>
      <div class="row"><span class="lbl">Phone</span>%(p1)s%(p2)s</div>
      <div class="row"><span class="lbl">Email</span><a href="mailto:%(email)s">%(email)s</a><a href="mailto:%(alt)s">%(alt)s</a></div>
      <div class="row"><span class="lbl">Office hours</span><span class="v">Monday to Friday, 8:00 am to 5:00 pm</span></div>
      <div class="row"><span class="lbl">KNEC code</span><span class="v">37616002</span></div>
    </div>
    <form class="form card" id="contactForm" data-to="%(email)s" novalidate>
      <h3 style="margin:0;font:600 1.15rem var(--ff-display)">Send a message</h3>
      <div><label for="cf-name">Your name</label><input id="cf-name" name="name" type="text" autocomplete="name" required></div>
      <div><label for="cf-email">Your email address</label><input id="cf-email" name="email" type="email" autocomplete="email" inputmode="email" required></div>
      <div><label for="cf-topic">Topic</label><select id="cf-topic" name="topic"><option value="">Choose a topic</option><option>Admissions enquiry</option><option>Fees and bursaries</option><option>Academic support</option><option>General enquiry</option></select></div>
      <div><label for="cf-message">Message</label><textarea id="cf-message" name="message" required></textarea></div>
      <button class="btn btn-gold" type="submit">Write the email</button>
      <p class="form-note" id="formNote" role="status" hidden></p>
    </form>
  </div>
</div></section>""" % dict(actions=actions, p1=phone_link(PHONES[0]), p2=phone_link(PHONES[1]), email=EMAIL, alt=EMAIL_ALT)
    return layout("contact.html", "Contact", "Phone, email and directions for Lirhanda Girls High School in Shinyalu, Kakamega County.",
                  page_head("Contact us", "We welcome enquiries from parents, guardians and partners.", "Contact"), body)


if __name__ == "__main__":
    pages = {"index.html": build_index(), "about.html": build_about(), "academics.html": build_academics(),
             "staff.html": build_staff(), "students.html": build_students(), "contact.html": build_contact()}
    for fname, content in pages.items():
        with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as fh:
            fh.write(content)
        print("wrote", fname, len(content), "bytes")
