import csv

def read_mapper(mapper_file, delimiter=";"):
    """Legge il file di mapping CSV e restituisce un dizionario {CODE: (DB_FIELD, DB_TYPE)}"""
    mapper = {}
    with open(mapper_file, newline="", encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=delimiter)
        for row in reader:
            if len(row) < 3:
                continue
            db_field, code, db_type = row
            mapper[code.strip()] = (db_field.strip(), db_type.strip())
    return mapper

def read_data(data_file, delimiter=";", encoding="cp1252"):
    """Legge il CSV dei dati e restituisce header codici e lista righe dati"""
    with open(data_file, newline="", encoding=encoding) as f:
        reader = csv.reader(f, delimiter=delimiter)
        codes = next(reader)
        _ = next(reader)  # header descrizioni ignorate
        rows = list(reader)
    return codes, rows
