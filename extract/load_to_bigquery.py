import pandas as pd
import config
from google.cloud import bigquery
import endpoints.all_houses_for_sale as all_houses_for_sale
import endpoints.all_houses_sold as all_houses_sold

PROJECT_ID = config.PROJECT_ID
DATASET_ID = config.DATASET_ID
FOR_SALE_HOUSES_TABLE_ID = config.FOR_SALE_HOUSES_TABLE_ID 
SOLD_HOUSES_WITHIN_SEVEN_DAYS_TABLE_ID = config.SOLD_HOUSES_WITHIN_SEVEN_DAYS_TABLE_ID 


def get_bigquery_client() -> bigquery.Client:
    return bigquery.Client(project=PROJECT_ID)

def load_dataframe_to_bigquery(
    client: bigquery.Client,
    df: pd.DataFrame,
    dataset_id: str, #maybe I should add a default value here.
    table_id: str,
    write_disposition: str = "WRITE_TRUNCATE_DATA",
) -> None:
    table_ref = f"{client.project}.{dataset_id}.{table_id}"
    job_config = bigquery.LoadJobConfig(write_disposition=write_disposition)

    load_job = client.load_table_from_dataframe(df, table_ref, job_config=job_config)
    load_job.result()

    table = client.get_table(table_ref)
    print(f"Loaded {load_job.output_rows} rows into {table_ref} "
          f"(table now has {table.num_rows} total rows).")

if __name__ == "__main__": 
    # Creating houses for sale dataframe
    houses_for_sale_dataframe = all_houses_for_sale.all_houses_for_sale_function()
    # Processing houses for sale dataframe
    processed_dataframe_for_sale = all_houses_for_sale.processing_data(houses_for_sale_dataframe)
    
    # Creating houses sold within 7 days dataframe
    houses_sold_seven_days_dataframe = all_houses_sold.all_houses_sold_seven_days_function()
    # Processing houses sold within 7 days dataframe
    processed_dataframe_sold = all_houses_sold.processing_data(houses_sold_seven_days_dataframe)
    
    # Create bigquery client
    client = get_bigquery_client()

    # Load data into table
    # houses for sale
    load_dataframe_to_bigquery(client, processed_dataframe_for_sale, DATASET_ID, FOR_SALE_HOUSES_TABLE_ID)
    # houses sold within the last 7 days
    load_dataframe_to_bigquery(client, processed_dataframe_sold, DATASET_ID, SOLD_HOUSES_WITHIN_SEVEN_DAYS_TABLE_ID)