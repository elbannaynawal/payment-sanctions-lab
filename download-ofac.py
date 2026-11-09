# Connect to OFAC, Download SDN.csv and save it under data
from pathlib import Path
# path lets python works with folders and files 
from pathlib import Path
# requests lets python communicate with website/API
import requests
import requests
# store the ofac download adress 
URL=("https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/SDN.csv")

DATA_DIR = Path("data")
OUTPUT_FILE = DATA_DIR / "sdn.csv"
# create dataif it doesn't already exist 
DATA_DIR.mkdir(exist_ok=True)
# actual internet request
response = requests.get(URL, timeout=60)
# if ofac return an http error stop the program
response.raise_for_status()

OUTPUT_FILE.write_bytes(response.content)
# saves what ofac return as 

print(f"OFAC data downloaded succefully to {OUTPUT_FILE}")