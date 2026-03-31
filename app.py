from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# ✅ Initialize Database
def init_db():
    conn = sqlite3.connect("records.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        number INTEGER,
        mode TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()


# ✅ Home Page
@app.route("/")
def index():
    return render_template("index.html")


# ✅ Generate Without Refresh
@app.route("/generate", methods=["POST"])
def generate():
    try:
        name = request.form.get("name", "")
        limit = int(request.form.get("limit", 0))
        mode = request.form.get("mode", "both")

        output = []

        for i in range(1, limit + 1):
            if mode == "both":
                output.append(f"{i} - {name}")
            elif mode == "text":
                output.append(name)
            elif mode == "number":
                output.append(str(i))

        result = "\n".join(output)

        # Save to DB
        conn = sqlite3.connect("records.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO records (name, number, mode) VALUES (?, ?, ?)",
            (name, limit, mode)
        )

        conn.commit()
        conn.close()

        return jsonify({"output": result})

    except Exception as e:
        return jsonify({"error": str(e)})


# if __name__ == "__main__":
#     app.run(debug=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)