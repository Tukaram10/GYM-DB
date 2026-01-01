import csv
from db import get_connection
from logger import log_info, log_error

def report_screen():
    query = "SELECT member_id,name,age,mobile,plan,join_date,expiry_date FROM members"
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(query)
        rows = cur.fetchall()
        conn.close()

        with open("members_report.csv","w",newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["ID","NAME","AGE","MOBILE","PLAN","JOIN","EXPIRY"])
            writer.writerows(rows)

        log_info("CSV REPORT GENERATED members_report.csv", query)
    except Exception as e:
        log_error(f"REPORT EXPORT FAILED {e}", query)
