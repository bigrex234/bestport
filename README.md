# REX — Developer & Creative Portfolio

A personal portfolio site for **Rex**: software developer, video editor and creative technologist. Built with Flask and deployed on Vercel.

## Preview

> Add a screenshot here: save it as `static/preview.png` and uncomment the line below.

<!-- ![Portfolio preview](static/preview.png) -->

## Features

- Dark, modern design with a purple accent
- Sticky profile sidebar with tech stack and creative tools
- Selected work grid (Rex AI, FUNAAB ONE, Rex Academic System, AnimeX)
- About, services and contact sections
- Fully responsive (desktop, tablet, mobile)
- Zero JavaScript, just HTML and CSS served by Flask

## Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS (Google Fonts: Space Grotesk, DM Sans, DM Mono)
- **Hosting:** Vercel

## Project Structure

```
portfolio/
├── app.py              # Flask app
├── vercel.json         # Vercel deployment config
├── requirements.txt    # Python dependencies
├── .gitignore
├── static/
│   └── pfp.jpg         # Profile picture
└── templates/
    └── index.html      # Portfolio page
```

## Run Locally

1. Clone the repo:
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
   cd YOUR_REPO
   ```

2. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Start the server:
   ```bash
   python app.py
   ```

5. Open http://127.0.0.1:5000

## Deploy on Vercel

1. Push this repo to GitHub.
2. Go to [vercel.com](https://vercel.com) and click **Add New → Project**.
3. Import the repo, keep the framework preset as **Other**, and click **Deploy**.

Every push to `main` redeploys automatically.

## Customize

- **Profile picture:** replace `static/pfp.jpg` (keep the same filename).
- **Content and links:** edit `templates/index.html` (bio, projects, social links, email).
- **Colors:** change the CSS variables at the top of the `<style>` block (`--purple`, `--bg`, etc.).

## Contact

- Email: hello@rex.dev
- TikTok: [@rex4u_](https://www.tiktok.com/@rex4u_)
- GitHub: [YOUR_USERNAME](https://github.com/YOUR_USERNAME)

## License

This project is for personal use. All rights reserved © 2026 Rex.
