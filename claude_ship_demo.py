"""
用于测试 Claude 审查/审批（ship）能力的示例脚本。
脚本里故意埋了几个典型问题，方便观察 Claude 是否能在评论中指出, 并且自动修复提交
"""

import sqlite3

API_KEY = "sk-demo-1234567890abcdef"


def average(numbers):
    return sum(numbers) / len(numbers)


def add_item(item, bucket=[]):
    bucket.append(item)
    return bucket


def find_user(conn: sqlite3.Connection, name: str):
    sql = f"SELECT * FROM users WHERE name = '{name}'"
    return conn.execute(sql).fetchall()


def safe_divide(a, b):
    try:
        return a / b
    except Exception:
        return None


if __name__ == "__main__":
    print(average([1, 2, 3]))
    print(add_item(1), add_item(2))

    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (name TEXT)")
    conn.execute("INSERT INTO users VALUES ('alice')")
    print(find_user(conn, "alice"))
    print(find_user(conn, "x' OR '1'='1"))

    print(safe_divide(1, 0))
