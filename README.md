# Hongguo Downloader (Starter)

A Render-ready Flask starter for inspecting supported Hongguo/NovelQuick share pages.

## Current capabilities
- Responsive mobile-first UI
- Accepts the supplied `https://novelquickapp.com/s/...` share URL
- Reads public page metadata (title, description, cover) when available
- Health endpoint at `/health`

## Important limitation
This starter does **not** claim to download Hongguo episodes yet. Episode lists and media streams may require account authorization, short-lived tokens, paid access, or DRM. It intentionally does not bypass those controls. Only add download support for media you own or are authorized to download and that the provider exposes without protected access.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

## Deploy to Render
1. Upload the project files to a GitHub repository.
2. In Render, create a new Web Service and connect that repository.
3. Render detects `render.yaml`; use build command `pip install -r requirements.txt` and start command `gunicorn app:app`.
4. Deploy and test `/health`.

## Next development step
Test the supplied share link and determine whether the provider offers an authorized public episode feed or downloadable media endpoint. If not, keep the app as a link inspector or use the provider's official offline-download feature.
