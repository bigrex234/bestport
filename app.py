from flask import Flask, render_template

app = Flask(__name__)

PROFILE = {
    "name": "Rex",
    "title": "Software Developer • Video Editor • Creative Technologist",
    "banner_line1": "I Build Software That",
    "banner_hl1": "Works",
    "banner_line2": "& Edits That Hit",
    "banner_hl2": "Hard",
    "bio": (
        "Software Engineering student, developer and video editor working at the "
        "intersection of technology and creativity. I turn ideas into things "
        "people can actually see, use and experience."
    ),
    "info": [
        ("📋", "Available for Freelance"),
        ("🎬", "Video Editor & Developer"),
        ("💼", "Fiverr"),
        ("🌍", "Abeokuta, Nigeria"),
    ],
    "email": "bigrexedits777@gmail.com",       # change this
    "links": {
        "TikTok": "https://www.tiktok.com/@rex4u_",
        "GitHub": "https://github.com/bigrex234",   # change this
        "Fiverr": "https://wa.me/message/M5BNAFSRML7VA1?src=qr",  # change this
    },
    "stats": [("Projects", "4+"), ("Edits", "100+"), ("Years Learning", "2+")],  # edit freely
}

PROJECTS = [
    {
        "category": "dev",
        "title": "Rex AI",
        "tag": "Flask • Groq • Auth",
        "desc": "AI-powered assistant with conversational AI, user authentication, chat history and extra intelligent features.",
        "url": "#",
    },
    {
        "category": "dev",
        "title": "FUNAAB ONE",
        "tag": "Campus Platform",
        "desc": "A campus-focused platform bringing student tools, tutorials, interactions and marketplace features into one place.",
        "url": "#",
    },
    {
        "category": "dev",
        "title": "Rex Academic System",
        "tag": "Productivity",
        "desc": "Personalized academic platform with a dynamic timetable and next-class info to make university life easier.",
        "url": "#",
    },
    {
        "category": "dev",
        "title": "Animex",
        "tag": "Anime Web Project",
        "desc": "An anime-focused web project built around my love for anime and digital experiences.",
        "url": "#",
    },
    {
        "category": "edit",
        "title": "AMV Edits",
        "tag": "After Effects",
        "desc": "Cinematic anime sequences synced to music with heavy motion and effects.",
        "url": "#",
    },
    {
        "category": "edit",
        "title": "Velocity & Phonk",
        "tag": "Rhythm Edits",
        "desc": "Beat-synced transitions, speed ramps and action/hype edits.",
        "url": "#",
    },
    {
        "category": "edit",
        "title": "Motion Graphics",
        "tag": "Typography & Motion",
        "desc": "Animated typography, compositions and creative motion design.",
        "url": "#",
    },
    {
        "category": "edit",
        "title": "Social Content",
        "tag": "Reels & Shorts",
        "desc": "Short-form videos and promo content for creators and brands.",
        "url": "#",
    },
]

SKILLS_DEV = ["Python", "Flask", "JavaScript", "HTML/CSS", "SQLite", "Git", "NumPy", "Pandas", "Scikit-learn"]
SKILLS_EDIT = ["After Effects", "Sapphire", "Boris FX", "Magic Bullet", "Twixtor", "Element 3D", "Flow"]


@app.route("/")
def index():
    return render_template(
        "index.html",
        p=PROFILE,
        projects=PROJECTS,
        skills_dev=SKILLS_DEV,
        skills_edit=SKILLS_EDIT,
    )


if __name__ == "__main__":
    app.run(debug=True)
