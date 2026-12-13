# Personal Expense Tracker

A simple command-line Expense Tracker built using Python. This project helps users manage daily expenses, calculate total spending, and view category-wise expense summaries.

## Features

- Add new expenses
- View all expenses
- Calculate total expenses
- View category-wise summaries
- Search expenses by name
- Update expense name, amount, and category
- Delete expenses
- Store expense records using JSON
- Input validation to prevent invalid data

## Technologies Used

- Python
- JSON
- Python Modules
- Exception Handling
- File Handling

## Project Structure

```text
Expense Tracker/
│
├── main.py
├── expenses.py
├── storage.py
├── test_storage.py
├── expenses.json
└── README.md
```

Note: `expenses.json` is generated locally to store expense records. Personal expense data should not be uploaded to GitHub.

## How to Run

1. Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd "Expense Tracker"
```

3. Run the application:

```bash
python main.py
```

## How It Works

The application provides a menu-driven interface. Users can select an operation, enter expense details, and manage their records.

Expense records are stored locally in a JSON file, allowing data to persist between application runs.

## Future Improvements

- Graphical user interface using Streamlit
- Monthly expense reports
- Expense visualization using charts
- Export reports to CSV

## Author

Gopi Sai

B.Tech Computer Science and Engineering (AI & ML)