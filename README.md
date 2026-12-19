# status-notifier

Posts an incident to a status page API.

```bash
pip install -r requirements.txt
cp .env.example .env   # put your API token into .env
python3 notifier.py "Database slow"
```

To preview the title and URL without an API token or sending a request:

```bash
python3 notifier.py "Database slow" --dry-run
```

Demo repository for the GitHub Copilot Masterclass (security module). The token in `.env.example` is a placeholder.
