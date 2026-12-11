# Rekon

A local expense claim application with editable employees and categories, claim search, previews, SQLite storage, backups and print-ready statements.

## Run

Requires Python 3.10 or later. On Windows run `Start Expense Claims.bat`, or run `python server.py` and open http://127.0.0.1:8765/. Keep the server running while using the app.

Claims are stored locally in `expense-claims.sqlite3`. The database and backups are excluded from version control. Use the in-app backup and restore options to transfer claims.

The local server is intended for use on one trusted computer and does not provide user accounts or concurrent multi-user access.
