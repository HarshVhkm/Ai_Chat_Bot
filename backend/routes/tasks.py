from flask import Blueprint, jsonify
from database import get_connection

tasks_bp = Blueprint("tasks", __name__)

@tasks_bp.route("/tasks", methods=["GET"])
def get_tasks():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT task, created_at FROM Tasks")
    rows = cursor.fetchall()

    conn.close()

    tasks = [{"task": row[0], "time": str(row[1])} for row in rows]

    return jsonify(tasks)
