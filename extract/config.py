import os
from google.cloud import secretmanager

# --- String Names ---
PROJECT_ID = "dolne-creations"
DATASET_ID = "dc_housing_project_raw_data"
FOR_SALE_HOUSES_TABLE_ID = "raw_houses_for_sale"
SOLD_HOUSES_WITHIN_SEVEN_DAYS_TABLE_ID = "raw_houses_sold_seven_days"

# --- API Base URL ---
REALTY_API_BASE_URL = "https://redfin.realtyapi.io/search"

# --- Secrets ---

# These secrets are stored within Google Secret Manager therefore, I need to create 
# a function that can access the secrets.

# To make this work locally, I needed to run gcloud auth application-default login 
# so that google knows my local environment is legit and create the secret function. 
# In a professional environment, I would store these in airflow or dagster so they are stored in 1 location.
def get_secret(secret_id: str, version: str = "latest"):
    """Fetch a secret's value from Google Secret Manager."""
    client = secretmanager.SecretManagerServiceClient()
    name = f"projects/{PROJECT_ID}/secrets/{secret_id}/versions/{version}"
    response = client.access_secret_version(request={"name": name})
    return response.payload.data.decode("UTF-8")


REALTY_API_KEY = get_secret("REALTY_API_KEY_Google_Secret") 
# BE AWARE: I honestly don't know if I should be storing/creating the key here. I think when I import this key, it will run this code and cost me time/compute
# SERVICE_ACCOUNT_KEY_DC_HOUSING_PROJECT = get_secret("SERVICE_ACCOUNT_KEY_DC_HOUSING_PROJECT_Google_Secret")
# This service account key is also stored in the location: "/Users/Dolne_Creations/Desktop/Personal_Projects_Master/Secured Info/Security Keys/dolne-creations-dc-housing-project.json"
