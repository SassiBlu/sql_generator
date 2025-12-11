import os
from data_reader import read_mapper, read_data
from formatter import format_value, generate_sql_insert

def generate_inserts(data_file, mapper_file, output_file, table_name="MY_TABLE", max_rows_per_file=10000):
    """Genera file SQL a partire da CSV di dati e mapping"""
    mapper = read_mapper(mapper_file)
    codes, data_rows = read_data(data_file)

    base_name, ext = os.path.splitext(output_file)
    file_index = 1
    row_count = 0

    out_sql = open(f"{base_name}_{file_index}{ext}", "w", encoding="utf-8")
    out_sql.write("SET DEFINE OFF;\n\n")

    for data_row in data_rows:
        fields, values = [], []

        for code, value in zip(codes, data_row):
            if code not in mapper:
                continue
            db_field, db_type = mapper[code]
            fields.append(db_field)
            values.append(format_value(value, db_type))

        if fields:
            sql = generate_sql_insert(table_name, fields, values)
            out_sql.write(sql)
            row_count += 1

            if row_count >= max_rows_per_file:
                out_sql.close()
                file_index += 1
                row_count = 0
                out_sql = open(f"{base_name}_{file_index}{ext}", "w", encoding="utf-8")
                out_sql.write("SET DEFINE OFF;\n\n")

    out_sql.close()
    print(f"✅ File SQL generati: {file_index} file, prefisso: {base_name}_*.sql")
