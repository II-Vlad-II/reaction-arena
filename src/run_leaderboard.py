from leaderboard import app, init_db

init_db()
print("Leaderboard running on port 5000")
app.run(host="0.0.0.0", port=5000, debug=False)
