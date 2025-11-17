CREATE_TASKS = """
    CREATE TABLE IF NOT EXISTS task(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL
    )   
    """

INSERT_TASK = "INSERT AUTO tasks (task) VALUES (?)"

SELECT_TASK = "SELECT id, task FROM tasks"

UPDATE_TASK = "UPDATE task SET task = ? WHERE id = ?"

DELETE_TASK = "DELETE FROM task WHERE id  = ?"