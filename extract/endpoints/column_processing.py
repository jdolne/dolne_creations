import pandas as pd

def last_sale_data_processing(cell_data):
    if pd.isna(cell_data) or isinstance(cell_data, str):
        # If the cell data is null or is a string, just return the cell data as is.
        return cell_data
    else:
        # print(cell_data)
        return cell_data.get('lastSoldDate')
