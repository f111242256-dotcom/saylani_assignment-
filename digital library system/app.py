import streamlit as st
from library import Book, Library, User

st.set_page_config(page_title="Digital Library System")

# Initialize session state
if "library" not in st.session_state:
    st.session_state.library = Library()

if "user" not in st.session_state:
    st.session_state.user = User(1, "Student")

library = st.session_state.library
user = st.session_state.user

st.title("📚 Digital Library Management System")

menu = st.sidebar.selectbox(
    "Menu",
    (
        "Add Book",
        "View Books",
        "Search Book",
        "Borrow Book",
        "Return Book",
        "Check Availability"
    )
)

# Add Book
if menu == "Add Book":
    st.subheader("Add New Book")
    book_id = st.text_input("Book ID")
    title = st.text_input("Title")
    author = st.text_input("Author")
    copies = st.number_input("Total Copies", min_value=1, step=1)

    if st.button("Add Book"):
        if book_id and title and author:
            library.add_book(Book(book_id, title, author, copies))
            st.success("Book added successfully")
        else:
            st.error("Fill all fields")

# View Books
elif menu == "View Books":
    st.subheader("All Books")
    books = list(library.get_all_books())
    if books:
        for book in books:
            st.write(
                f"{book.book_id} | {book.title} | {book.author} | "
                f"{book.available_copies}/{book.total_copies}"
            )
    else:
        st.info("No books available")

# Search Book
elif menu == "Search Book":
    st.subheader("Search Book")
    search_type = st.radio("Search by", ["Title", "Author"])
    keyword = st.text_input("Enter keyword")

    if keyword:
        if search_type == "Title":
            results = library.search_by_title(keyword)
        else:
            results = library.search_by_author(keyword)

        if results:
            for book in results:
                st.write(f"{book.title} by {book.author}")
        else:
            st.warning("No results found")

# Borrow Book
elif menu == "Borrow Book":
    st.subheader("Borrow Book")
    book_id = st.text_input("Book ID")

    if st.button("Borrow"):
        if library.borrow_book(book_id):
            user.borrow_book(book_id)
            st.success("Book borrowed")
        else:
            st.error("Book not available or wrong ID")

# Return Book
elif menu == "Return Book":
    st.subheader("Return Book")
    book_id = st.text_input("Book ID")

    if st.button("Return"):
        if library.return_book(book_id):
            user.return_book(book_id)
            st.success("Book returned")
        else:
            st.error("Invalid return")

# Check Availability
elif menu == "Check Availability":
    st.subheader("Check Availability")
    book_id = st.text_input("Book ID")

    if book_id:
        if book_id in library.books:
            book = library.books[book_id]
            st.info(f"Available Copies: {book.available_copies}")
        else:
            st.error("Book not found")

