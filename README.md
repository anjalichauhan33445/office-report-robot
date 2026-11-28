# OfficeReportRobot

A Python automation project that turns sales data from multiple Excel workbooks into a weekly PDF report and emails it automatically.

The report is generated from the files in `sales/`. The project can be run manually, or scheduled with `cron` to run every **Monday at 8:00 AM**.

## Features

- Reads and combines multiple `.xlsx` sales workbooks using **Polars**.
- Calculates revenue for each record using `Units × Unit Price`.
- Summarizes total units and revenue by **region** and **product**.
- Sorts both summaries by revenue in descending order.
- Creates a Matplotlib bar chart of revenue by region.
- Generates a PDF containing the reporting date range, regional summary, chart, and product summary using **FPDF2**.
- Emails the generated PDF through Gmail SMTP using Python's `smtplib` and `EmailMessage`.
- Supports scheduled execution through `cron`.

## Project structure

```text
OfficeReportRobot/
├── sales/                  # Input Excel workbooks
│   ├── east.xlsx
│   ├── north.xlsx
│   ├── south.xlsx
│   └── west.xlsx
├── output/                 # Generated at runtime
│   ├── revenue_by_region.png
│   └── report.pdf
├── main.py                 # Data processing, chart, and PDF generation
├── emailer.py              # Gmail SMTP email functionality
├── pyproject.toml          # Project metadata and dependencies
├── uv.lock                 # Locked dependency versions
├── .env.example            # Example environment-variable configuration
├── .gitignore
└── README.md
```

## Requirements

- Python **3.12 or later**
- [uv](https://docs.astral.sh/uv/) for installing the project dependencies
- A Gmail account with a Google **App Password** for SMTP authentication

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/OfficeReportRobot.git
cd OfficeReportRobot
```

### 2. Install dependencies

```bash
uv sync
```

This installs the dependencies declared in `pyproject.toml` using the versions recorded in `uv.lock` and creates the project virtual environment.

### 3. Configure email credentials

Create your local `.env` file from the example:

```bash
cp .env.example .env
```

Add your Gmail address and Gmail App Password to `.env`:

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
```

The application loads these values in `emailer.py` and uses Gmail SMTP over SSL (`smtp.gmail.com`, port `465`). Use a Google App Password rather than your normal Gmail password. Never commit `.env` or share its contents.

**Recipient note:** In the current implementation, `main.py` sets the recipient to `emailer.EMAIL_ADDRESS`, so the report is sent to the same address used as the sender. Change `mail_receiver` in `main.py` if you want it delivered to a different address.

### 4. Add sales workbooks

Place the Excel files in the `sales/` directory. The script reads all `.xlsx` files in that folder and combines them.

The workbooks are expected to have these columns with consistent names and compatible data types:

| Column | Description |
|---|---|
| `Date` | Date of the sales record |
| `Region` | Sales region |
| `Product` | Product name |
| `Units` | Number of units sold |
| `Unit Price` | Price per unit |

The `Date` column is used to determine the report's date range. `Units` and `Unit Price` are multiplied to calculate `Revenue`.

## Run the project

Run the script from the project root:

```bash
uv run python main.py
```

The generated files are saved in `output/`:

- `revenue_by_region.png` — bar chart showing revenue by region.
- `report.pdf` — PDF report with regional and product summaries and the chart.

After generating the PDF, the script sends it as an email attachment.

## Schedule it with cron (Monday, 8:00 AM)

The cron entry is configured on the machine running the project; it is not stored in this repository. To schedule it on macOS or Linux:

1. From the project directory, get its absolute path:

   ```bash
   pwd
   ```

2. Open your crontab:

   ```bash
   crontab -e
   ```

3. Add the following line, replacing `/absolute/path/to/OfficeReportRobot` with the actual absolute path to the project:

   ```cron
   0 8 * * 1 cd /absolute/path/to/OfficeReportRobot && /absolute/path/to/OfficeReportRobot/.venv/bin/python main.py >> /absolute/path/to/OfficeReportRobot/cron.log 2>&1
   ```

The schedule fields mean `minute hour day-of-month month day-of-week`: `0 8 * * 1` runs at **8:00 AM every Monday**, using the machine's local timezone.

Useful commands:

```bash
crontab -l                 # View scheduled jobs
tail -f cron.log           # Follow the cron log
```

The computer must be awake and available at the scheduled time. If it is sleeping or powered off, cron may not run the job as expected. The cron command uses absolute paths because cron does not necessarily start with the same working directory or environment as an interactive terminal.

## Tech stack

| Technology | Purpose |
|---|---|
| Python | Application logic and automation |
| Polars | Reading, combining, and aggregating Excel data |
| Matplotlib | Revenue chart generation |
| FPDF2 | PDF report generation |
| python-dotenv (via `dotenv`) | Loading email configuration from `.env` |
| `smtplib` and `EmailMessage` | Sending the PDF through Gmail SMTP |
| uv | Dependency and environment management |
| cron | Weekly scheduling |

## Notes and limitations

- The report covers the minimum and maximum dates found in the combined input data; it does not currently filter the data to only the previous week.
- All Excel workbooks should use the expected column names and compatible formats.
- The script currently assumes that at least one valid workbook exists in `sales/`.
- The recipient is currently the same as the configured sender address unless `mail_receiver` is changed in `main.py`.
- The cron schedule is machine-level configuration and must be added separately on the machine where the project runs.

## Security

- Keep `.env` out of Git and never publish email credentials or App Passwords.
- Check that the sample sales workbooks do not contain confidential or personally identifiable information before publishing them.
- Generated reports, charts, virtual environments, Python cache files, and cron logs should not be committed unless you deliberately want to share sanitized examples.

---

Made to automate repetitive sales reporting — from Excel workbooks to an emailed PDF report.
