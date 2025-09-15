from Extract import extracted_text   # raw PDF text
from Transform import transform_pdf
from Load import connect_to_sql, insert_data


def main():

    
    # Transform text → DataFrame
    df = transform_pdf(extracted_text)

    # Connect to SQL Server
    sql_engine = connect_to_sql()

    # Load into SQL table
    insert_data(sql_engine, df, "pdf_documents")
    print(df.head())

if __name__ == "__main__":
    main()
