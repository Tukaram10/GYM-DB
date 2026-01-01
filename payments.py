from db import get_connection
from logger import log_info, log_error

def payment_screen():
    query = """
    UPDATE members
    SET expiry_date = expiry_date + INTERVAL '30 days'
    WHERE member_id = %s
    """
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(query, (1,))
        conn.commit()
        conn.close()

        log_info("PAYMENT DONE MEMBER_ID=1 EXPIRY EXTENDED", query)
    except Exception as e:
        log_error(f"PAYMENT ERROR {e}", query)
