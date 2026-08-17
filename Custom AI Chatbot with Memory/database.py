"""
database.py

Handles chat database.
"""

import sqlite3 
connection = sqlite3.connect(
    "chat.db",
    check_same_thread=False
)
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS chat_history (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    role TEXT,

    message TEXT

)
""")
connection.commit()
def save_message(role,message):
    """
    Saves one chat message to the database.
    """

    cursor.execute(
        """
        INSERT INTO chat_history (role, message)
        VALUES (?, ?)
        """,
        (role, message)
    )

    connection.commit()
def load_messages():
    """
    Returns all chat messages.
    """

    cursor.execute(
        """
        SELECT role, message
        FROM chat_history
        """
    )

    rows = cursor.fetchall()

    history = []

    for role, message in rows:

        history.append(
            {
                "role": role,
                "content": message
            }
        )

    return history
def clear_database():
    """
    Deletes all chat messages.
    """

    cursor.execute(
        """
        DELETE FROM chat_history
        """
    )

    connection.commit()
