from generator import generate_inserts

def main():
    data_file = "path/to/data.csv"
    mapper_file = "path/to/mapper.csv"
    output_file = "path/to/output.sql"
    table_name = "MY_TABLE"

    generate_inserts(data_file, mapper_file, output_file, table_name)

if __name__ == "__main__":
    main()
