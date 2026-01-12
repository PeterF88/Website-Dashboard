# Website Dashboard

A modern, responsive dashboard for visualizing user and tournament metrics stored in a PostgreSQL database.

## Prerequisites

- **Python 3.x**: Required for the Flask backend.
- **Node.js** (Optional): Required for the JavaScript database utility script.
- **PostgreSQL**: A running instance of PostgreSQL.

## Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd Website-Dashboard
   ```

2. **Environment Variables**:
   Create a `.env` file in the root directory and add your PostgreSQL connection string:
   ```env
   DATABASE_URL=postgresql://username:password@host:port/database_name
   ```

3. **Install Dependencies**:
   Open a terminal and run:
   ```bash
   pip install flask flask-cors psycopg2-binary python-dotenv
   ```
   *(Note: Using `psycopg2-binary` is recommended for most development environments to avoid compilation issues.)*

## Running the Application

1. **Start the Flask Server**:
   ```bash
   python app.py
   ```
   The dashboard will be available at `http://127.0.0.1:5000`.

2. **Verify Database Connection (Optional)**:
   You can check if your database schema is correctly detected using the utility scripts:
   - **Python**: `python db_check.py`
   - **Node.js**: `npm install pg dotenv` then `node db_check.js`

## Features

- **Active Users**: Displays the count of users with more than one tournament entry.
- **Total Entries**: Shows the total number of tournament entries.
- **Entry Distribution**: Lists users (by email) and their corresponding number of tournament entries.
