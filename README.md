# Views Tracker (fully automatic)

Every day at 7:00 PM IST a GitHub Action fetches total views for your 3 channels
from the YouTube Data API, saves them to `history.json`, and the dashboard
(`index.html`, hosted on GitHub Pages) shows the latest numbers.

## Setup (about 10 minutes, easiest on a computer)

### 1. Get a free YouTube API key
1. Go to https://console.cloud.google.com and create a project (any name).
2. Open "APIs & Services" > "Library", search "YouTube Data API v3", click Enable.
3. Open "APIs & Services" > "Credentials" > "Create credentials" > "API key". Copy it.

### 2. Create the GitHub repo
1. Sign in at https://github.com and create a new repository named `views-tracker`.
   Public is simplest, because free GitHub Pages needs a public repo.
2. Upload every file from this folder, keeping the `.github/workflows/update.yml`
   path. The "Add file > Upload files" button works. Drag the whole folder in.

### 3. Add your API key as a secret
Repo > Settings > Secrets and variables > Actions > New repository secret.
Name: `YT_API_KEY`. Value: the key from step 1.

### 4. Turn on the dashboard
Repo > Settings > Pages > Source: "Deploy from a branch" > Branch: `main` / root > Save.
Your dashboard will be at `https://YOUR-USERNAME.github.io/views-tracker/`.

### 5. Test it
Repo > Actions > "Update views" > Run workflow. After about 30 seconds,
`history.json` should have a new entry. Refresh the dashboard.

## Notes
- Your history so far is seeded in `history.json` (Dec 19, 2026).
- GitHub can start scheduled jobs a few minutes late, which is normal.
- If you ever rename channels or add one, edit the `IDS` list in `update.py`.
- The API key is only used inside the GitHub Action. Never put it in index.html.
