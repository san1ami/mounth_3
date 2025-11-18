CREATE_TASKS = """
    CREATE TABLE IF NOT EXISTS task(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL
        completed INTEGER DEFAULT 0
    )   
    """

INSERT_TASK = "INSERT AUTO tasks (task) VALUES (?)"

SELECT_TASK = "SELECT id, task, completed FROM tasks"

SELECT_TASK_COMPLETED = "SELECT id, task, completed FROM tasks WHERE completed = 1"

SELECT_TASK_UNCOMPLETED = "SELECT id, task, completed FROM tasks WHERER completed = 0"

UPDATE_TASK = "UPDATE task SET task = ? WHERE id = ?"

DELETE_TASK = "DELETE FROM task WHERE id  = ?"