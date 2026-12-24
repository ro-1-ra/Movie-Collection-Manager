import tkinter as tk
from tkinter import messagebox
import sqlite3

# ---------------- DATABASE ----------------

# Connect to SQLite database
conn = sqlite3.connect("movies.db")
cursor = conn.cursor()

# Create movie table
cursor.execute("""
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    genre TEXT,
    year INTEGER,
    rating REAL
)
""")

conn.commit()


# ---------------- FUNCTIONS ----------------

# Display movies
def display_movies():
    movie_list.delete(0, tk.END)

    cursor.execute("SELECT * FROM movies")
    movies = cursor.fetchall()

    for movie in movies:
        movie_list.insert(
            tk.END,
            f"ID: {movie[0]} | {movie[1]} | {movie[2]} | "
            f"{movie[3]} | Rating: {movie[4]}"
        )


# Add movie
def add_movie():

    title = title_entry.get()
    genre = genre_entry.get()
    year = year_entry.get()
    rating = rating_entry.get()

    # Check empty fields
    if title == "" or genre == "" or year == "" or rating == "":
        messagebox.showwarning(
            "Warning",
            "Please enter all details"
        )
        return

    # Insert movie into database
    cursor.execute(
        "INSERT INTO movies (title, genre, year, rating) VALUES (?, ?, ?, ?)",
        (title, genre, year, rating)
    )

    conn.commit()

    messagebox.showinfo(
        "Success",
        "Movie added successfully"
    )

    # Clear input boxes
    title_entry.delete(0, tk.END)
    genre_entry.delete(0, tk.END)
    year_entry.delete(0, tk.END)
    rating_entry.delete(0, tk.END)

    # Automatically display updated movies
    display_movies()


# Search movie
def search_movie():

    title = search_entry.get()

    movie_list.delete(0, tk.END)

    cursor.execute(
        "SELECT * FROM movies WHERE title LIKE ?",
        ('%' + title + '%',)
    )

    movies = cursor.fetchall()

    for movie in movies:
        movie_list.insert(
            tk.END,
            f"ID: {movie[0]} | {movie[1]} | {movie[2]} | "
            f"{movie[3]} | Rating: {movie[4]}"
        )


# Delete movie
def delete_movie():

    selected = movie_list.curselection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a movie"
        )
        return

    movie = movie_list.get(selected[0])

    # Get movie ID
    movie_id = movie.split("|")[0].replace("ID:", "").strip()

    # Delete movie
    cursor.execute(
        "DELETE FROM movies WHERE id = ?",
        (movie_id,)
    )

    conn.commit()

    messagebox.showinfo(
        "Success",
        "Movie deleted successfully"
    )

    # Display updated list
    display_movies()


# ---------------- GUI ----------------

root = tk.Tk()

root.title("Movie Collection Manager")
root.geometry("650x550")


# Heading
heading = tk.Label(
    root,
    text="Movie Collection Manager",
    font=("Arial", 20, "bold")
)

heading.pack(pady=15)


# Movie details frame
frame = tk.Frame(root)
frame.pack(pady=10)


# Movie title
tk.Label(
    frame,
    text="Movie Title"
).grid(row=0, column=0, padx=10, pady=5)

title_entry = tk.Entry(
    frame,
    width=30
)

title_entry.grid(row=0, column=1)


# Genre
tk.Label(
    frame,
    text="Genre"
).grid(row=1, column=0, padx=10, pady=5)

genre_entry = tk.Entry(
    frame,
    width=30
)

genre_entry.grid(row=1, column=1)


# Year
tk.Label(
    frame,
    text="Year"
).grid(row=2, column=0, padx=10, pady=5)

year_entry = tk.Entry(
    frame,
    width=30
)

year_entry.grid(row=2, column=1)


# Rating
tk.Label(
    frame,
    text="Rating"
).grid(row=3, column=0, padx=10, pady=5)

rating_entry = tk.Entry(
    frame,
    width=30
)

rating_entry.grid(row=3, column=1)


# Add Movie button
tk.Button(
    root,
    text="Add Movie",
    width=20,
    command=add_movie
).pack(pady=5)


# Search section
search_frame = tk.Frame(root)
search_frame.pack(pady=10)


tk.Label(
    search_frame,
    text="Search Title"
).pack(side=tk.LEFT)


search_entry = tk.Entry(
    search_frame,
    width=25
)

search_entry.pack(side=tk.LEFT, padx=5)


tk.Button(
    search_frame,
    text="Search",
    command=search_movie
).pack(side=tk.LEFT)


# Movie list
movie_list = tk.Listbox(
    root,
    width=80,
    height=12
)

movie_list.pack(pady=10)


# Delete button
tk.Button(
    root,
    text="Delete Selected Movie",
    width=20,
    command=delete_movie
).pack(pady=5)


# Display existing movies automatically when program starts
display_movies()


# Start the GUI
root.mainloop()


# Close database
conn.close()
