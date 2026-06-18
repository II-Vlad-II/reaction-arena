import sqlite3
import threading
from flask import Flask, jsonify

app = Flask(__name__)
DB = "scores.db"

def init_db():
    db = sqlite3.connect(DB)
    db.execute("""
        CREATE TABLE IF NOT EXISTS scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            p1_name TEXT,
            p2_name TEXT,
            p1_score INTEGER,
            p2_score INTEGER,
            winner INTEGER,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    db.commit()
    db.close()

def save_score(p1_name, p2_name, p1_score, p2_score, winner):
    try:
        db = sqlite3.connect(DB)
        db.execute("""
            CREATE TABLE IF NOT EXISTS scores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                p1_name TEXT,
                p2_name TEXT,
                p1_score INTEGER,
                p2_score INTEGER,
                winner INTEGER,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        db.execute(
            """INSERT INTO scores 
               (p1_name, p2_name, p1_score, p2_score, winner) 
               VALUES (?,?,?,?,?)""",
            (p1_name, p2_name, p1_score, p2_score, winner))
        db.commit()
        db.close()
    except Exception as e:
        print("Score save error:", e)

@app.route("/leaderboard")
def leaderboard():
    db = sqlite3.connect(DB)
    rows = db.execute(
        """SELECT p1_name, p2_name, p1_score, p2_score, winner, timestamp 
           FROM scores ORDER BY timestamp DESC LIMIT 20"""
    ).fetchall()
    db.close()
    result = []
    for row in rows:
        result.append({
            "p1_name": row[0] or "Player 1",
            "p2_name": row[1] or "Player 2",
            "p1_score": row[2],
            "p2_score": row[3],
            "winner": row[4],
            "timestamp": row[5]
        })
    return jsonify(result)

@app.route("/")
def index():
    db = sqlite3.connect(DB)
    rows = db.execute(
        """SELECT p1_name, p2_name, p1_score, p2_score, winner, timestamp 
           FROM scores ORDER BY timestamp DESC LIMIT 20"""
    ).fetchall()
    db.close()

    html = """
    <html>
    <head>
        <title>Reaction Arena Leaderboard</title>
        <style>
            body { background: black; color: white; font-family: Arial;
                   text-align: center; padding: 40px; }
            h1 { color: #00ff88; font-size: 60px; }
            table { margin: auto; border-collapse: collapse; width: 90%; }
            th { background: #222; color: #00ff88; padding: 20px; font-size: 22px; }
            td { padding: 18px; font-size: 22px; border-bottom: 1px solid #333; }
            .p1 { color: #3264ff; font-weight: bold; }
            .p2 { color: #ff3232; font-weight: bold; }
            .winner { color: #00ff88; font-weight: bold; }
        </style>
    </head>
    <body>
        <h1>REACTION ARENA</h1>
        <h2>Leaderboard</h2>
        <table>
            <tr>
                <th>Player 1</th>
                <th>Score</th>
                <th>Player 2</th>
                <th>Score</th>
                <th>Winner</th>
                <th>Date</th>
            </tr>
    """

    for row in rows:
        p1_name = row[0] or "Player 1"
        p2_name = row[1] or "Player 2"

        if row[4] == 1:
            winner_txt = p1_name
        elif row[4] == 2:
            winner_txt = p2_name
        else:
            winner_txt = "Draw"

        html += f"""
            <tr>
                <td class='p1'>{p1_name}</td>
                <td class='p1'>{row[2]}</td>
                <td class='p2'>{p2_name}</td>
                <td class='p2'>{row[3]}</td>
                <td class='winner'>{winner_txt}</td>
                <td>{row[5]}</td>
            </tr>
        """

    html += """
        </table>
    </body>
    </html>
    """
    return html

def start_server():
    init_db()
    thread = threading.Thread(
        target=lambda: app.run(host="0.0.0.0", port=5000, debug=False))
    thread.daemon = True
    thread.start()
    print("Leaderboard running on http://your-pi-ip:5000")

if __name__ == "__main__":
    start_server()
