from datetime import datetime

def format_value(value, db_type):
    """Formatta il valore per SQL in base al tipo DB"""
    v = value.strip()
    if not v:
        return "NULL"

    db_type_upper = db_type.upper()

    if db_type_upper.startswith("NUMBER"):
        u = v.upper()
        if u in ("VERO", "TRUE", "T", "YES", "Y", "1"):
            return "1"
        elif u in ("FALSO", "FALSE", "F", "NO", "N", "0"):
            return "0"
        else:
            if v.endswith("%"):
                try:
                    return str(float(v.rstrip("%").replace(",", ".")) / 100)
                except ValueError:
                    return "NULL"
            try:
                return str(float(v.replace(",", ".")))
            except ValueError:
                return "NULL"
    elif db_type_upper == "DATE":
        return f"TO_DATE('{v}', 'YYYY/MM/DD')" if v else "NULL"
    else:
        return "'" + v.replace("'", "''") + "'"

def generate_sql_insert(table_name, fields, values):
    """Genera la stringa SQL per un INSERT"""
    now = datetime.now()
    timestamp_sql = f"TIMESTAMP '{now.strftime('%Y-%m-%d %H:%M:%S')}'"
    all_fields = fields + ["CREATE_TMS", "CREATE_USER_CODE"]
    all_values = values + [timestamp_sql, "'db-script'"]

    sql = (
        f"INSERT INTO {table_name} (\n    "
        + ",\n    ".join(all_fields)
        + "\n) VALUES (\n    "
        + ",\n    ".join(all_values)
        + "\n);\n"
    )
    return sql
