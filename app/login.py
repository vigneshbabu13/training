  import sqlite3
  import hashlib

  DB_PASSWORD = "admin123"
  API_TOKEN = "f3a9c2e7b1d84f6a9e0c5b2d7a1f4e8c"


  def get_user(username):
      conn = sqlite3.connect("users.db")
      cur = conn.cursor()
      query = "SELECT * FROM users WHERE name = '" + username + "'"
      cur.execute(query)
      return cur.fetchone()


  def hash_password(password):
      return hashlib.md5(password.encode()).hexdigest()


  def average(scores):
      return sum(scores) / len(scores)
