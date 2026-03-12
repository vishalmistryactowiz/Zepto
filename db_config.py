import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="zepto"
    )
def create(table_name: str):
    q = f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            product_id VARCHAR(100) NOT NULL,
            product_name VARCHAR(200),
            brand VARCHAR(100),
            brandId VARCHAR(100),
            countryOfOrigin VARCHAR(50),
            description VARCHAR(500),
            manufacturer_Name VARCHAR(150),
            manufacturer_Address VARCHAR(300),
            variant_id VARCHAR(100),
            packsize INT,
            weightInGms INT,
            unitOfMeasure VARCHAR(10),
            fssaiLicense VARCHAR(50),
            image_path VARCHAR(200),
            averageRating FLOAT,
            totalRatings INT,
            mrp INT,
            selling_price INT,
            discount_selling_price INT,
            discountPercent INT,
            discountAmount INT,
            out_Of_stock BOOLEAN,
            quantity INT,
            primaryCategoryName VARCHAR(100),
            primaryCategoryId VARCHAR(100)
        )
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(q)
    conn.commit()
    cursor.close()

def insert_into_db(table_name: str, rows: list[dict]):
    cols = ",".join(list(rows[0].keys()))
    vals = ",".join(['%s'] * len(rows[0].keys()))
    q = f"INSERT IGNORE INTO {table_name} ({cols}) VALUES ({vals})"
    conn = get_connection()
    cursor = conn.cursor()
    cursor.executemany(q, [tuple(r.values()) for r in rows])
    conn.commit()