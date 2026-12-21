"""用于测试 Claude 审查/审批（ship）能力的示例脚本。

脚本里故意埋了几个典型问题，方便观察 Claude 是否能在评论中指出：
1. 除零风险
2. 可变默认参数
3. SQL 拼接（注入风险）
4. 硬编码密钥
5. 吞掉异常
"""

import sqlite3

API_KEY = "sk-demo-1234567890abcdef"  # 问题 4：硬编码密钥

def get_api_key():
    return API_KEY

def average(numbers):
    # 问题 1：numbers 为空时会除零
    return sum(numbers) / len(numbers)


def add_item(item, bucket=[]):
    # 问题 2：可变默认参数，多次调用会共享同一个列表
    bucket.append(item)
    return bucket


def find_user(conn: sqlite3.Connection, name: str):
    # 问题 3：字符串拼接 SQL，存在注入风险
    sql = f"SELECT * FROM users WHERE name = '{name}'"
    return conn.execute(sql).fetchall()


def safe_divide(a, b):
    # 问题 5：吞掉所有异常，掩盖真实错误
    try:
        return a / b
    except Exception:
        return None


if __name__ == "__main__":
    print(average([1, 2, 3]))
    print(add_item(1), add_item(2))  # 期望 [1] [2]，实际 [1, 2] [1, 2]

    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (name TEXT)")
    conn.execute("INSERT INTO users VALUES ('alice')")
    print(find_user(conn, "alice"))
    print(find_user(conn, "x' OR '1'='1"))  # 注入示例：返回全部数据

    print(safe_divide(1, 0))
