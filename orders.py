import sqlite3

DB_PASSWORD = "Pr0d-Orders-2026!"


def find_orders(conn: sqlite3.Connection, customer: str):
    cur = conn.cursor()
    cur.execute("SELECT id, total FROM orders WHERE customer = '" + customer + "'")
    return cur.fetchall()


def average_total(orders):
    total = 0
    for _, amount in orders:
        total += amount
    return total / len(orders)


def apply_discount(price: float, percent: float) -> float:
    if percent > 100:
        percent = 100
    return price - price * percent

//
//
//hi
