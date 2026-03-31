# Job Application Mail Analyzer

A premium web application built to analyze `.mbox` (Mailbox) files and automatically extract job application assessment deadlines for popular platforms and companies.

## Prerequisites

Before you begin, ensure you have the following installed on your local machine:
- **Python 3.9+**: [Download and install Python](https://www.python.org/downloads/)
- **Git**: [Download and install Git](https://git-scm.com/downloads)

## Getting Started

Follow these step-by-step instructions to set up the project locally from scratch.

### 1. Clone the Repository
Clone the repository to your local machine using Git and navigate into the project directory:

```bash
git clone https://github.com/itu-itis24-yasary23/job-application-analyzer.git
cd job-application-analyzer
```

### 2. Set up a Virtual Environment
It is heavily recommended to use a virtual environment so you don't clutter your global Python packages.

```bash
# Create the virtual environment
python3 -m venv venv

# Activate the virtual environment
# On macOS / Linux:
source venv/bin/activate

# On Windows:
# venv\Scripts\activate
```

### 3. Install Dependencies
Install the required packages (`Flask` and `beautifulsoup4`) via `pip`:

```bash
pip install flask beautifulsoup4
```

### 4. Run the Application
Finally, start the Flask backend development server:

```bash
FLASK_APP=app.py flask run
```

The application should start up instantly. You can access the UI by opening your web browser and navigating to:
**[http://127.0.0.1:5000/](http://127.0.0.1:5000/)**

### 5. Usage
1. Open your browser to the local URL.
2. Export your emails using a service like Google Takeout and locate your `.mbox` file.
3. Drag and drop your `.mbox` file directly onto the upload zone.
4. Your deadlines will instantly populate in the data table!
