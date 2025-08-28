import tkinter as tk
from tkinter import messagebox


class Book():

    def __init__(self, author, title, price, inventory):
        
        self.author = author
        self.title = title
        self.price = price
        self.inventory = inventory


    def sell(self,quantity):

        if self.inventory >= quantity:

            self.inventory = self.inventory - quantity
            return True
        else:
            print("The inventory is not as large as your order.")
            return False


    def add_inventory(self, amount):

        if amount >= 0:

            self.inventory = self.inventory + amount
        else:

            print("فقط باید عدد صحیح و غیر منفی وارد کنید!")



def search(books_list, term, criteria):

    found_books = []

    search_term = term.lower()

    for book in books_list:
        if criteria == 'title':
            if search_term in book.title.lower():
                found_books.append(book)


        elif criteria == 'author':
            if search_term in book.author.lower():
                found_books.append(book)
        else:
            print("your term not found!")


    return found_books



sales_records = []
def process_sale(book_to_sell, quantity_sold):

    
    
    sale_successful  = book_to_sell.sell(quantity_sold)

    if sale_successful:

        sale_record = {
            'title': book_to_sell.title,
            'quantity': quantity_sold,
            'price': book_to_sell.price
        }
    
        sales_records.append(sale_record)
        print('The sale was successfully recorded.') 

    else:
        print('Sale not recorded.')




def generate_sales_report(sales_records):

    total_books_sold  = 0 # تعداد کل کتاب های فروخته شده
    total_revenue  = 0  # درآمد کل فروش


    for sale in sales_records:
        
        total_books_sold += sale['quantity']

        revenue_from_this_sale  = sale['quantity'] * sale['price'] # درآمد این فروش
        total_revenue  += revenue_from_this_sale


    print('------- Sales report --------')
    print(f'Total number of books sold: {total_books_sold}')
    print(f'Total income: {total_revenue}')


    return total_revenue, total_books_sold




books_list = []



def show_menu():

    print('\n--- Bookstore menu ---')
    print('1. add book')
    print('2. sale')
    print('3. search')
    print('4. sale report')
    print('5. display all book')
    print('6. exit')

    choice = input('Enter the item option number: ')

    return choice




def add_new_book():
        print("\n--- Add Book ---")
        try:
            author = input('author of book: ')
            title = input('title of book: ')
            price = int(input('price of book: '))
            inventory  = int(input('inventory of book: '))

            new_book = Book(author, title, price, inventory)
            books_list.append(new_book)

            print(f"Book {title} added successfully.")

        except ValueError:
            print("Error! Price and inventory must be numbers. Try again.")


def sell_book():

    print('\n --- sell book ---')

    search_term = input('Enter the title or author of the book you are looking for: ')
    if not search_term:
        return
    
    found_books_title = search(books_list, search_term, 'title')
    found_books_author = search(books_list, search_term, 'author')   
    found_books = found_books_title + found_books_author


    found_books = list(dict.fromkeys(found_books))

    if not found_books:
        print('No books with these specifications were found.')
        return
    
    elif len(found_books) == 1:
        book_to_sell = found_books[0]
        print(f'Book {book_to_sell.title} found.')

    else:
        print("Multiple books found. Please select one.")

        for index, book in enumerate(found_books):

            print(f'{index+1:} {book.title}, (author: {book.author})')

            try:
                choice = int(input('Enter the desired book number: '))
                if 1 <= choice <= len(found_books):
                    book_to_sell = found_books[choice - 1]
                else:
                    print('Invalid number.')
                    return


            except ValueError:
                print('Invalid input. Please enter a number.')
                return
            

    try:
        quantity = int(input(f'How many of book ({book_to_sell.title}) do you want to sell?'))
        process_sale(book_to_sell, quantity)

    except ValueError:
        print('Just enter a number!')




def handle_search():

    print("\n--- Book search ---")

    term = input("enter search term: ")
    if not term:
        return
    
    criteria = ""

    while True:
        try:
            choice = int(input('Choose what the search criteria are. 1.title , 2.author just enter a number:'))

            if choice == 1:
                criteria = "title"
                break
            elif choice == 2:
                criteria = "author"
                break

            else:
                print('The selection is invalid. Please enter the number 1 or 2.')
            

        except ValueError:
            print('Invalid Input! Enter a number.')


    

    results = search(books_list, term, criteria)


    print("\n--- Search results ---")

    if not results:
        print("No books were found matching your search.")
    else:

        for book in results:
            print(f'title: {book.title}, author: {book.author}, price: {book.price}, inventory: {book.inventory}')



def display_all_books ():

    if not books_list:
        print('No books were found')

    else:
    
        for book in books_list:

            print(f'title: {book.title}, author: {book.author}, price: {book.price}, inventory: {book.inventory}')






while True:
    user_choice = show_menu()

    if user_choice == '1':
        add_new_book()
        

    elif user_choice == '2':
        sell_book()

    elif user_choice == '3':

        handle_search()

    
    elif user_choice == '4':

        generate_sales_report(sales_records)

    elif user_choice == '5':

        display_all_books()
    
    elif user_choice == '6':

        print('You have exited the program.')

        break

    else: 
        print('Your selection is incorrect. Please try again.')



        

