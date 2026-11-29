# Office Report Robot

**Automated weekly sales reporting using Python.**

OfficeReportRobot processes sales data from multiple Excel workbooks, generates a PDF report with revenue insights and visualizations, and automatically emails the report every Monday at **8:00 AM** using cron.

## Screenshots

### Generated PDF Report

![Sales Report](screenshots/report-preview.png)

### Automated Email

![Email Preview](screenshots/email-preview.png)

## Features

- Combines multiple Excel workbooks using **Polars**.
- Calculates revenue using `Units × Unit Price`.
- Analyzes sales by region and product.
- Generates revenue visualizations using **Matplotlib**.
- Creates PDF reports using **FPDF2**.
- Emails reports through **Gmail SMTP**.
- Automates weekly execution using **cron**.

## Tech Stack

Python · Polars · Matplotlib · FPDF2 · python-dotenv · SMTP · uv · cron

## Project Structure

```text
OfficeReportRobot/
├── sales/                  # Input Excel files
├── output/                 # Generated PDF and charts
├── screenshots/            # README screenshots
├── main.py                 # Data processing and report generation
├── emailer.py              # Email automation
├── pyproject.toml
├── uv.lock
├── .env.example
├── .gitignore
└── README.md
```

### Setup & Installation

#### 1. Clone the repository**

```bash
git clone https://github.com/anjalichauhan33445/office-report-robot.git
cd office-report-robot
```

#### 2. Install dependencies

```bash
uv sync
```

##### 3. Configure email credentials

```bash
cp .env.example .env
```

Add your Gmail credentials to `.env`:

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
```

Use a Google App Password instead of your regular Gmail password. Never commit `.env`.

#### 4. Add sales data

Place Excel workbooks inside `sales/`. Each workbook must contain:

| Column | Description |
| :--- | :--- |
| Date | Sales transaction date |
| Region | Sales region |
| Product | Product name |
| Units | Units sold |
| Unit Price | Price per unit |

## Run the Project

```bash
uv run python main.py
```

The application processes the Excel files, generates the PDF and revenue chart inside `output/`, and emails the PDF report.

## Weekly Automation with Cron

To schedule automatic execution every Monday at 8:00 AM (macOS/Linux):

```bash
crontab -e
```

Add the following entry, replacing the project path with your absolute path:

```cron
0 8 * * 1 cd /absolute/path/to/OfficeReportRobot && /absolute/path/to/OfficeReportRobot/.venv/bin/python main.py >> /absolute/path/to/OfficeReportRobot/cron.log 2>&1
```

Verify the scheduled job:

```bash
crontab -l
```

The schedule follows the machine's local timezone. The computer must be awake and available at the scheduled time.

## Important Notes

- The report uses the minimum and maximum dates present in the input data; it does not automatically filter to the previous week.
- The current email recipient is the sender's address unless changed in `main.py`.
- Cron must be configured separately on the machine running the application.

---

**OfficeReportRobot — From Excel spreadsheets to automated email reports.**
