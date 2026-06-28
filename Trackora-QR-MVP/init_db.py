import sqlite3
import uuid

DB_PATH = "trackora_local.db"

STUDENTS = [
    ("Anita Das", "OR4W22JRN5XG2Y2O", "JBSWY3DPEHPK3PXP"),
    ("Rohan Mohanty", "OR4W22JRN5XG2Y2O", "K5XWY3DPEBPK4PXP"),
    ("Priya Sharma", "JBSWY3DPEHPK3PXQ", "L6YXZ4EQFQQL5QYQ"),
    ("Arun Patel", "K5XWY3DPEBPK4PYR", "M7ZYAFRGGRM6RZR"),
    ("Sunita Verma", "L6YXZ4EQFQQL5QZS", "N8AZBGSHHSN7SAS"),
    ("Vikram Singh", "M7ZYAFRGGRM6RAT", "O9BACHTHHT08TBT"),
    ("Deepa Nair", "N8AZBGSHHSN7SBU", "P0CBDIUIIU19UCU"),
    ("Suresh Reddy", "O9BACHTHHT08TCV", "Q1DCEJVVJV20VDV"),
    ("Kavita Joshi", "P0CBDIUIIU19UDW", "R2EDFKWWKW31WEW"),
    ("Amit Rao", "Q1DCEJVVJV20VEX", "S3FEGLXXLX42XFX"),
    ("Pooja Mehta", "R2EDFKWWKW31WFY", "T4GFHMYMY53YGY"),
    ("Manoj Gupta", "S3FEGLXXLX42XGZ", "U5HGINZNZ64ZHZ"),
    ("Neha Kapoor", "T4GFHMYMY53YHA", "V6IHJOAOA75AIA"),
    ("Rajesh Kumar", "U5HGINZNZ64ZIB", "W7JIKPBPB86BJB"),
    ("Smita Patil", "V6IHJOAOA75AJC", "X8KJLQCQC97CKC"),
    ("Ravi Deshmukh", "W7JIKPBPB86BKD", "Y9LKMRDRD08DLD"),
    ("Lakshmi Iyer", "X8KJLQCQC97CLE", "Z0MLNSESE19EME"),
    ("Ganesh Pillai", "Y9LKMRDRD08DMF", "A1NMOTFTF20FNF"),
    ("Meena Menon", "Z0MLNSESE19ENG", "B2ONPUGUG31GOG"),
    ("Karthik Rajan", "A1NMOTFTF20FOH", "C3POQVHVH42HPH"),
    ("Asha Nambiar", "B2ONPUGUG31GPI", "D4QPRWIWI53IQI"),
    ("Siddharth Bose", "C3POQVHVH42HQJ", "E5RQSXJXJ64JRJ"),
    ("Rekha Chatterjee", "D4QPRWIWI53IRK", "F6SRTYKYK75KSK"),
    ("Prakash Sen", "E5RQSXJXJ64JSL", "G7TSUZLZL86LTL"),
    ("Nandini Ghosh", "F6SRTYKYK75KTM", "H8UTVAMAM97MUM"),
    ("Vivek Saxena", "G7TSUZLZL86LUN", "I9VUWBNBN08NVN"),
    ("Shweta Agarwal", "H8UTVAMAM97MVO", "J0WVXCOCO19OWO"),
    ("Dinesh Yadav", "I9VUWBNBN08NWP", "K1XWYDPDP20PXP"),
    ("Tara Bhatt", "J0WVXCOCO19OXQ", "L2YXZEQEQ31QYQ"),
    ("Hari Krishnan", "K1XWYDPDP20PYR", "M3ZYAFRFR42RZR"),
    ("Kiran Bajaj", "L2YXZEQEQ31QZS", "N4AZBGSGS53SAS"),
    ("Arvind Tiwari", "M3ZYAFRFR42RAT", "O5BACHTHT64TBT"),
    ("Ritu Thakur", "N4AZBGSGS53SBU", "P6CBDIUIV75UCU"),
    ("Mohan Mishra", "O5BACHTHT64TCV", "Q7DCEJVJW86VDV"),
    ("Divya Kulkarni", "P6CBDIUIV75UDW", "R8EDFKWKW97WEW"),
    ("Naveen Hegde", "Q7DCEJVJW86VEX", "S9FEGLXLA08XFX"),
    ("Jyoti Pandey", "R8EDFKWKW97WFY", "T0GFHMYMB19YGY"),
    ("Umesh Shinde", "S9FEGLXLA08XGZ", "U1HGINZNC30ZHZ"),
    ("Vidya Srinivas", "T0GFHMYMB19YHA", "V2IHJOAOD41AIA"),
    ("Abhishek Choudhury", "U1HGINZNC30ZIB", "W3JIKPBPE52BJB"),
    ("Shalini Tripathi", "V2IHJOAOD41AJC", "X4KJLQCQF63CKC"),
    ("Rohit Bhatia", "W3JIKPBPE52BKD", "Y5LKMRDRG74DLD"),
    ("Priti Rana", "X4KJLQCQF63CLE", "Z6MLNSESF85EME"),
    ("Sandeep Wagh", "Y5LKMRDRG74DMF", "A7NMOTFTG96FNF"),
    ("Bhavna Jain", "Z6MLNSESF85ENG", "B8ONPUGUH07GOG"),
    ("Aditya Badami", "A7NMOTFTG96FOH", "C9POQVHVI18HPH"),
    ("Sneha Philip", "B8ONPUGUH07GPI", "D0QPRWIWJ29IQI"),
    ("Vijay Anand", "C9POQVHVI18HQJ", "E1RQSXJXK30JRJ"),
    ("Shruti Shetty", "D0QPRWIWJ29IRK", "F2SRTYKYL41KSK"),
    ("Nikhil Wadia", "E1RQSXJXK30JSL", "G3TSUZLZM52LTL"),
    ("Lata Mangesh", "F2SRTYKYL41KTM", "H4UTVAMAN63MUM"),
    ("Prasad Bhonsle", "G3TSUZLZM52LUN", "I5VUWBNBO74NVN"),
    ("Sonali Desai", "H4UTVAMAN63MVO", "J6WVXCOCP85OWO"),
    ("Kedar Apte", "I5VUWBNBO74NWP", "K7XWYDPDQ96PXP"),
    ("Gauri Phadke", "J6WVXCOCP85OXQ", "L8YXZEQER07QYQ"),
    ("Chetan Bhagat", "K7XWYDPDQ96PYR", "M9ZYAFRFS18RZR"),
    ("Rashmi Kulkarni", "L8YXZEQER07QZS", "N0AZBGSTT29TAS"),
    ("Sachin Bhowmick", "M9ZYAFRFS18RAT", "O1BACHTUU30UBT"),
    ("Sujata Mohapatra", "N0AZBGSTT29SBU", "P2CBDIVV41VUC"),
    ("Debashish Panda", "O1BACHTUU30TCV", "Q3DCEJWW52WVD"),
    ("Mamata Swain", "P2CBDIVV41UDW", "R4EDFKXX63XWE"),
    ("Biswajit Samal", "Q3DCEJWW52VEX", "S5FEGLYY74YXF"),
    ("Sanghamitra Behera", "R4EDFKXX63WFY", "T6GFHMZZ85ZYG"),
    ("Pradeep Rout", "S5FEGLYY74XGZ", "U7HGINAA06AZH"),
    ("Suchitra Dash", "T6GFHMZZ85YHA", "V8IHJOBB17BAI"),
    ("Akshay Parida", "U7HGINAA06AZIB", "W9JIKPCC28CBJ"),
    ("Namita Bisoyi", "V8IHJOBB17BAJC", "X0KJLQDD39DCK"),
    ("Subrat Jena", "W9JIKPCC28CBKD", "Y1LKMRED40EDL"),
    ("Sipra Mallick", "X0KJLQDD39DCLE", "Z2MLNSFE51FEM"),
    ("Sanjib Barik", "Y1LKMRED40EDMF", "A3NMOTGF62GFN"),
    ("Monalisa Sahoo", "Z2MLNSFE51FENG", "B4ONPUHG73HGO"),
    ("Tapan Kar", "A3NMOTGF62GFOH", "C5POQVIH84IHP"),
    ("Swapna Sethi", "B4ONPUHG73HGPI", "D6QPRWJI95JIQ"),
    ("Lalatendu Pradhan", "C5POQVIH84IHQJ", "E7RQSXKJ06KJR"),
    ("Anjali Mishra", "D6QPRWJI95JIRK", "F8SRTYLK17LKS"),
    ("Himanshu Sekhar", "E7RQSXKJ06KJSL", "G9TSUZML28MLT"),
    ("Rina Brahma", "F8SRTYLK17LKTM", "H0UTVANM39NMU"),
    ("Partha Sahu", "G9TSUZML28MLUN", "I1VUWBNO40ONV"),
    ("Sushree Lenka", "H0UTVANM39NMVO", "J2WVXCOP51POW"),
    ("Ashok Dalei", "I1VUWBNO40ONWP", "K3XWYDPQ62QPX"),
    ("Dipti Routray", "J2WVXCOP51POXQ", "L4YXZEQR73RQY"),
    ("Bibhuti Nayak", "K3XWYDPQ62QPYR", "M5ZYAFRS84SRZ"),
    ("Sharmistha Das", "L4YXZEQR73RQZS", "N6AZBGST95TSA"),
    ("Pabitra Mahanta", "M5ZYAFRS84SRAT", "O7BACHIT06UTB"),
    ("Jhunu Sethy", "N6AZBGST95TSBU", "P8CBDJUV17VUC"),
    ("Dhananjay Panda", "O7BACHIT06UTCV", "Q9DCEKVW28WVD"),
    ("Barsha Pani", "P8CBDJUV17VUDW", "R0EDFLWX39XWE"),
    ("Soumya Ranjan", "Q9DCEKVW28WVEX", "S1FEGMXY40YXF"),
    ("Madhusmita Bhoi", "R0EDFLWX39XWFY", "T2GFHNYZ51ZYG"),
    ("Prasant Choudhury", "S1FEGMXY40YXGZ", "U3HGIOZA62AZH"),
    ("Rekhita Moharana", "T2GFHNYZ51ZYHA", "V4IHJPAB73BAI"),
    ("Goutam Sahu", "U3HGIOZA62AZIB", "W5JIKQBC84CBJ"),
    ("Kabita Pradhan", "V4IHJPAB73BAJC", "X6KJLRCD95DCK"),
    ("Makaranda Swain", "W5JIKQBC84CBKD", "Y7LKMADE06EDL"),
    ("Labangi Sethi", "X6KJLRCD95DCLE", "Z8MLNBEF17FEM"),
]

def init_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS student_whitelist (
        student_id TEXT PRIMARY KEY,
        route_id TEXT NOT NULL,
        student_name TEXT NOT NULL,
        shared_secret TEXT NOT NULL,
        parent_phone TEXT DEFAULT NULL,
        last_boarding DATETIME,
        last_bus_id TEXT,
        last_sms_status TEXT,
        last_sms_msgid TEXT,
        last_sms_time DATETIME
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS scan_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        status TEXT NOT NULL,
        event_type TEXT NOT NULL,
        latitude REAL,
        longitude REAL,
        scan_method TEXT DEFAULT 'qr'
    );
    """)

    cursor.execute("DELETE FROM student_whitelist")

    for name, secret, _ in STUDENTS:
        uid = str(uuid.uuid4())
        cursor.execute(
            "INSERT INTO student_whitelist (student_id, route_id, student_name, shared_secret) VALUES (?, ?, ?, ?)",
            (uid, "ROUTE_10", name, secret),
        )

    conn.commit()
    conn.close()
    print(f"[INIT] Database '{DB_PATH}' initialized with {len(STUDENTS)} students on ROUTE_10.")

if __name__ == "__main__":
    init_database()
