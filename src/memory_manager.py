
import json
from src.database import get_connection


def get_or_create_user(username):
    """Find an existing user or create a new user."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT user_id FROM users WHERE username = ?",
        (username,)
    )

    result = cursor.fetchone()

    if result:
        user_id = result[0]
    else:
        cursor.execute(
            "INSERT INTO users (username) VALUES (?)",
            (username,)
        )
        user_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return user_id


def save_memory(user_id, memory_key, memory_value):
    """Save or update a user's persistent memory."""
    connection = get_connection()
    cursor = connection.cursor()

    if not isinstance(memory_value, str):
        memory_value = json.dumps(memory_value)

    cursor.execute("""
        INSERT INTO conversation_memory
            (user_id, memory_key, memory_value)
        VALUES (?, ?, ?)
        ON CONFLICT(user_id, memory_key)
        DO UPDATE SET
            memory_value = excluded.memory_value,
            updated_at = CURRENT_TIMESTAMP
    """, (user_id, memory_key, memory_value))

    connection.commit()
    connection.close()

    return True


def get_memory(user_id, memory_key):
    """Retrieve a specific item from a user's memory."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT memory_value
        FROM conversation_memory
        WHERE user_id = ? AND memory_key = ?
    """, (user_id, memory_key))

    result = cursor.fetchone()
    connection.close()

    if result is None:
        return None

    try:
        return json.loads(result[0])
    except (json.JSONDecodeError, TypeError):
        return result[0]


def get_all_memories(user_id):
    """Retrieve all stored memories for a user."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT memory_key, memory_value
        FROM conversation_memory
        WHERE user_id = ?
    """, (user_id,))

    results = cursor.fetchall()
    connection.close()

    memories = {}

    for key, value in results:
        try:
            memories[key] = json.loads(value)
        except (json.JSONDecodeError, TypeError):
            memories[key] = value

    return memories


def delete_memory(user_id, memory_key):
    """Delete a specific memory."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM conversation_memory
        WHERE user_id = ? AND memory_key = ?
    """, (user_id, memory_key))

    deleted = cursor.rowcount > 0

    connection.commit()
    connection.close()

    return deleted
