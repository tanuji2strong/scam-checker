import os
import mysql.connector
from dotenv import load_dotenv


load_dotenv()

def connect():
    settings = {
        "host": os.getenv("DB_HOST"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "database": os.getenv("DB_NAME"),
    }
    # A hosted database needs an encrypted, verified connection; local MySQL does not set this
    if os.getenv("DB_SSL_CA"):
        settings["ssl_ca"] = os.getenv("DB_SSL_CA")
        settings["ssl_verify_cert"] = True
        settings["ssl_verify_identity"] = True
    return mysql.connector.connect(**settings)

def count_checks_today():
    try:
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM checks WHERE checked_at >= CURDATE()")
        count = cursor.fetchone()[0]
        conn.close()
        return count
    except Exception as e:
        print("count failed:", e)
        return None

# The message and its flagged phrases are never stored, so save_check does not receive the message
def save_check(result):
    try:
        conn = connect()
        cursor=conn.cursor()

        sql = "INSERT INTO checks (message, risk, scam_type, red_flags, judge) VALUES (%s, %s, %s, %s, %s)"
        values = ("", result["risk"], result["scam_type"], "[]", result["judge"])
        cursor.execute(sql,values)
        conn.commit()
        new_id=cursor.lastrowid
        conn.close()
        return new_id
    except Exception as e:
        print("save failed:", e)
        return None
if __name__ == "__main__":
    fake = {"risk": "low", "scam_type": "none", "red_flags": [], "judge": "keyword"}
    print(save_check(fake))
