# Bookstore Management System (Command-Line Interface)

This is a simple, text-based application built with Python to manage the inventory and sales of a small bookstore. The program uses Object-Oriented principles to handle books, track sales, and generate reports, all through an interactive command-line interface (CLI).



## Features

* **Book Management**:
    * Add new books with details like title, author, price, and initial stock level.
    * Update stock automatically when a book is sold or restocked.
    * Display a complete list of all available books and their current inventory.

* **Sales Tracking**:
    * Process book sales, with validation to prevent selling more books than are in stock.
    * Keep a detailed record of every transaction, including the book title, quantity sold, and price per unit.

* **Search Functionality**:
    * Easily search the entire book inventory by either **title** or **author**.
    * The search is case-insensitive and supports partial matches for a better user experience.

* **Reporting**:
    * Generate an aggregate sales report showing the **total number of books sold** and the **total revenue** generated from all sales.

## Getting Started

### Prerequisites

* Python 3.x installed on your system.

### How to Run

1.  Clone this repository or download the source code to your local machine.
2.  Open your terminal or command prompt and navigate to the project directory.
3.  Run the main script:
    ```bash
    python main.py
    ```
4.  The application menu will appear in your terminal. Follow the on-screen prompts to manage your bookstore.

## Project Structure

* **`main.py`** (or your main script file): Contains the `Book` class, all business logic (search, sales processing, reporting), and the main application loop for the text-based UI.
* **`.gitignore`**: Configured to ignore Python's cache files (`__pycache__`).
* **`README.md`**: This file, providing an overview of the project.

## Future Development

This project serves as the logical backend for a more complete application. The next planned phase is:

* **Implement a Graphical User Interface (GUI)**: The primary goal is to replace the text-based interface with a user-friendly graphical interface using **Tkinter**, making the application more accessible and visually appealing.
* **Data Persistence**: Add functionality to save the `books_list` and `sales_records` to a file (like JSON or CSV) so that data is preserved between application runs.