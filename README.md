# Rekon

Rekon is a local expense-claim application for recording business expenses, reviewing previous claims and printing a statement or saving it as a PDF. It supports travel and non-travel claims.

## Screenshots

The screenshots use fictional sample data

### Claim workspace

Create an expense claim, review its breakdown and search previous records

![Rekon claim workspace showing sample employee details, an expense breakdown and saved-record search](docs/screenshots/claim-workspace.jpg)

### Claim preview

Preview a saved claim and its payer totals without changing the current form

![Rekon preview of a sample claim with payer totals](docs/screenshots/claim-preview.jpg)

## Features

- Record employee details, claim type, submission date and optional travel details
- Add and edit expense categories and employee names and designations
- Record the date, description, category, payer, payment method and amount for each expense
- See category totals and separate totals for expenses paid by the company and employee
- Save, search, preview, reopen and delete previous claims
- Print a claim or use the browser's **Save as PDF** destination
- Export and restore JSON backups and store claims locally in SQLite

## Requirements

- Python 3.10 or newer, with the standard library and SQLite support
- A current desktop browser with JavaScript enabled
- Git, if cloning from GitHub

No additional Python packages, Node.js installation or cloud account are required.

## Setup and launch

### 1. Get the code

```bash
git clone https://github.com/ChakraDeep8/Rekon.git
cd Rekon
```

Alternatively, download the repository as a ZIP file from GitHub and extract it to a folder on your computer.

### 2. Check Python

On Windows, open PowerShell or Command Prompt and run:

```powershell
python --version
```

On macOS or Linux, run:

```bash
python3 --version
```

Install Python 3.10 or newer if necessary. On Windows, make sure Python is available on your PATH. The server requires Python's standard `sqlite3` module.

### 3. Start the app

**Windows:** double-click `Start Expense Claims.bat`. The launcher starts the server and opens the app in your default browser. Keep the server window open while using Rekon.

Alternatively, run this command from the project folder:

```powershell
python server.py
```

**macOS or Linux:** run:

```bash
python3 server.py
```

If the browser does not open automatically, visit **http://127.0.0.1:8765/**. Leave the terminal running while using the app. To stop the server, return to the terminal and press **Ctrl+C**, or close the launcher window.

## Create and save a claim

1. Under **Claim details**, select an employee. To add an employee, choose **Add employee** in the employee dropdown and enter their name and designation. Choose **Edit selected employee** to change an existing entry.
2. Select **Travel** or **Non-travel** and enter the submission date. For travel, enter travel dates and number of days.
3. Under **Add expense**, enter the expense date and description. Select a category, payment mode, payer and amount. Bank payments also require a bank method.
4. Select **Add expense** and repeat for each expense. Use **Edit** or **Remove** in the breakdown to make changes.
5. Review the totals, then select **Save claim** beneath the total. A confirmation appears when the SQLite save completes.

Choose **Add category** or **Edit selected category** in the category dropdown to maintain the list. The payer can be **Company**, **Employee** or **Not specified**. Expenses without a specified payer appear in a separate total.

## Find, preview, edit and print

1. Scroll to **Saved claims** and enter an employee name or submission date in the search field. Dates can be entered as `DD/MM/YYYY` or `YYYY-MM-DD`.
2. Select a matching claim from **Previous records**.
3. Select **Preview** to review it without changing the current form, or **Open** to load it for editing. Opening replaces unsaved form contents after confirmation.
4. After editing, select **Save claim** to update the saved record.
5. To print or create a PDF, open the claim, choose **Claim actions → Print / Save as PDF**, then select a printer or the browser's **Save as PDF** destination.

Deleting a claim from the saved-record list removes it from the database after confirmation. Keep a backup if you may need the record again.

## Data and backups

- When running through the local server, claims and settings are stored in `expense-claims.sqlite3` in the project folder. The database is created when needed.
- Under **Claim actions**, select **Download backup** to export a JSON file. Store it in a safe location.
- Select **Restore backup** to load an exported JSON file. **Restore replaces the current saved claims, categories and employees** after confirmation. Download a current backup first if you need to keep them.
- To transfer records to another installation, export a backup from the original app and restore it in the destination app.
- Opening `index.html` directly uses browser storage instead of the SQLite server. Browser storage is separate from `http://127.0.0.1:8765/`; use backup and restore to transfer those claims.
- The database and exported backup files are excluded by `.gitignore`. The repository does not contain your live claim data.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| The page does not open | Confirm that `python server.py` is still running, then open `http://127.0.0.1:8765/` |
| `python` is not recognised | Install Python or add it to PATH; on macOS/Linux, try `python3` |
| Port 8765 is already in use | Stop the other Rekon server or application using the port, then start Rekon again |
| SQLite is unavailable or a save fails | Check that the server is running and you can write to the project folder. Keep the page open and retry; export a backup if needed |
| Previous claims are missing | Check whether you opened the file directly or used localhost, and whether the same database or backup was used |
| PDF layout is not as expected | Choose A4 paper in the browser print dialog and review the print preview before saving |

## Local-use limitations

Rekon is designed for a trusted computer. The server listens on the local loopback address and does not provide user authentication, hosted access or multi-user conflict handling. Use one browser tab to edit claims at a time. Rekon records expense information; it does not make payments or send claims for approval.
