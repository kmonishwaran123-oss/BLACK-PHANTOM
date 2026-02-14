🚀 How to Run

1.Insert your actual api key in the .env file (no double quotes)

2.Run these commands in terminal one by one
 
pip install -r requirements.txt
python app.py

Or use `make run` (requires `make`):

1. `make run` — creates a virtualenv, installs requirements, and runs the app using the venv's Python.

Notes:
- Copy `.env.example` to `.env` and put your `GEMINI_API_KEY` there (no quotes) before running.
- On Windows, `make` may not be available by default; use Git Bash, WSL, or run the PowerShell steps from the prior section.


3. To push your code to github, run these commands

git init
git add .
git commit -m "Initial commit: Added content summarizer project"
git remote add origin https://github.com/your-username/your-repo-name.git
git push -u origin master   # or `git push -u origin main` for newer Git setups


