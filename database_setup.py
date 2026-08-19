import sqlite3

def create_database():
    # Connect to (or create) the database file
    connection = sqlite3.connect("rag_database.db")
    cursor = connection.cursor()

    # Define table schema
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_name TEXT NOT NULL,
            chunk_text TEXT NOT NULL,
            vector TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()
    print("Database and table created successfully.")

if __name__ == "__main__":
    create_database()