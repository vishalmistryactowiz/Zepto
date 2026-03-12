from parser import read_data, parser
from db_config import create, insert_into_db

file_path = r"C:\Users\vishal.mistry\Downloads\aloo tikki_Adyar_0.html.gz"

table_name = "zepto_products"

if __name__ == "__main__":
    
    all_data = read_data(file_path)

    raw_data = parser(all_data)

    # writes(raw_data)

    create(table_name)

    insert_into_db(table_name, raw_data)

    print(f"{len(raw_data)} rows inserted successfully")