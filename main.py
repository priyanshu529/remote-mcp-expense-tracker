from fastmcp import FastMCP
import sqlite3
import os

DB_PATH=os.path.join(os.path.dirname(__file__),"expense.db")
CATEGORIES_PATH=os.path.join(os.path.dirname(__file__),"categories.json")
mcp=FastMCP(name="Expense Tracker")
def init_db():
    with sqlite3.connect(DB_PATH) as c:
        c.execute("""
        CREATE TABLE IF NOT EXISTS expenses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        amount REAL NOT NULL,
        category TEXT NOT NULL,
        subcategory TEXT DEFAULT '',
        note TEXT DEFAULT '')
        """)

init_db()

@mcp.tool
def add_expense(date,amount,category,subcategory="",note=""):
    """Add a new expense entry to the database."""
    with sqlite3.connect(DB_PATH) as c:
        curr=c.execute(
            "INSERT INTO expenses(date,amount,category,subcategory,note) VALUES (?,?,?,?,?)",
            (date,amount,category,subcategory,note)
        )
        return {"status":"ok","id":curr.lastrowid}

@mcp.tool
def list_expense():
    """display the enpense list to user"""
    with sqlite3.connect(DB_PATH) as c:
        curr=c.execute("SELECT id,date,amount,category,subcategory,note FROM expenses ORDER BY id ASC")
        cols=[d[0] for d in curr.description]
        return [dict(zip(cols,r)) for r in curr.fetchall()]

@mcp.resource("expense://categories",mime_type="application/json")
def categories():
    with open(CATEGORIES_PATH,"r",encoding="utf-8") as f:
        return f.read()

if __name__=="__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)