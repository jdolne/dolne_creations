import config
import requests
import pandas as pd

import endpoints.column_processing as column_processing

def all_houses_sold_seven_days_function():

    # Variables necessary for pagination and dataframe creation.
    endpoint_specific_url = config.REALTY_API_BASE_URL + "/bylocation"
    page_variable = 1
    pagination = True
    creating_dataframe = []

    while pagination:
    
        params = {
            "locationName": "Washington",
            "locationSubName": "DC",
            "resultCount":1000,
            "page":page_variable,
            "searchType": "Sold",
            "soldWithin": "Last_7_Days"
        }

        headers = {
            "x-realtyapi-key": config.REALTY_API_KEY
        }

        response = requests.get(endpoint_specific_url, headers=headers, params=params)
        response_json_value = response.json()

        for element in response_json_value['searchResults']:
            creating_dataframe.append(element['homeData'])

        page_variable += 1
        pagination = response_json_value["nextPage"]

        if page_variable > 2:
            # BE AWARE: I should consider removing the while loop entirely. In what situation where will more than 1000 houses be sold within a week.
            break
    
    df = creating_dataframe
    return df

def processing_data(created_dataframe):
    # This list will have the results of my per row transformations placed within it. 
    # It eventually wil be turned from a list of dictionaries into a dataframe.
    staging_dataframe = []

    for row in created_dataframe:

        # I will put the finished dictionary within this empty dictionary and then append the dictionary 
        # onto a new list. This process is quicker than indexing and iterating over every element.
        # Columns I didn't use but maybe should: brokers ,bathInfo -- to find more information on the bathrooms ,photoUrls
        individual_row_transformation = {}

        # The key/value pairs within the empty dictionary
        individual_row_transformation["property_id"] = row.get("propertyId")

        individual_row_transformation["listing_id"] = row.get("listingId")

        individual_row_transformation["mls_id"] = row.get("mlsId")

        individual_row_transformation["listing_url"] = row.get("url")

        individual_row_transformation["data_source_id"] = row.get("dataSourceId")

        individual_row_transformation["new_construction"] = row.get("listingMetadata").get("isNewConstruction",False)

        individual_row_transformation["property_type"] = row.get("propertyType")

        individual_row_transformation["last_sale_date"] = column_processing.last_sale_data_processing(row.get("lastSaleData").get("lastSoldDate")) # This column required a special function because it is sometimes NA.

        individual_row_transformation["beds"] = row.get("beds")

        individual_row_transformation["baths"] = row.get("baths")

        individual_row_transformation["price"] = row.get("priceInfo").get("amount")

        individual_row_transformation["square_footage"] = row.get("sqftInfo").get("amount") # Still needs to be turned into an integer

        individual_row_transformation["listing_date"] = row.get("daysOnMarket").get("listingAddedDate")

        individual_row_transformation["year_built"] = row.get("yearBuilt").get("yearBuilt")

        individual_row_transformation["lot_size"] = row.get("lotSize").get("amount")

        individual_row_transformation["hoa_dues"] = row.get("hoaDues").get("amount")

        individual_row_transformation["full_baths"] = row.get("fullBaths")

        individual_row_transformation["partial_baths"] = row.get("partialBaths")

        individual_row_transformation["latitude"] = row.get("addressInfo").get("centroid").get("centroid").get("latitude")

        individual_row_transformation["longitude"] = row.get("addressInfo").get("centroid").get("centroid").get("longitude")

        individual_row_transformation["street_address"] = row.get("addressInfo").get("formattedStreetLine")

        individual_row_transformation["possibly_the_apartment_number_if_multiple_units"] = row.get("addressInfo").get("unitNumberDisplayLevel")

        individual_row_transformation["city"] = row.get("addressInfo").get("city")

        individual_row_transformation["state_id"] = row.get("addressInfo").get("state")

        individual_row_transformation["zip"] = row.get("addressInfo").get("zip")

        individual_row_transformation["service_policy_id"] = row.get("servicePolicyId")

        # appending the processed row results into the list of json values.
        staging_dataframe.append(individual_row_transformation)

    final_dataframe = pd.DataFrame(staging_dataframe)

    final_dataframe = final_dataframe.astype({"year_build": "int64", "full_baths": "int64"})
    # Long term I want to type cast all columns, I most likely will need to use astype rather than this methed but right now I don't want to change this.
    final_dataframe[['last_sale_date']] = final_dataframe[['last_sale_date']].apply(pd.to_datetime) 

    return final_dataframe.drop_duplicates()


