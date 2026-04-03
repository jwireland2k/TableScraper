# Importing the required libraries
import requests
import pandas as pd
from bs4 import BeautifulSoup

# Downloading contents of the web page
url = 'https://roguey.co.uk/x4/ships/'
data = requests.get(url, timeout=10).text

# Creating BeautifulSoup object
soup = BeautifulSoup(data, 'html.parser')
print(soup)

# Verifying tables and their classes
print('Classes of each table:')
for table in soup.find_all('table'):
    print(table.get('class'))

# Creating list with all tables
tables = soup.find_all('table')
table = soup.find('table', class_='board_table sortable')

# Defining of the dataframe
df = pd.DataFrame(columns=['Ship Name', 'Steering', 'Price', 'Speed', 'Travel', 'Cargo','W/T','Hull','Shield','Crew','D/H'])

# Collecting Ddata
for row in table.tbody.find_all('tr'):
    # Find all data for each column
    columns = row.find_all('td')

    if(columns != []):
        ship_name = columns[0].text.strip()
        steering = columns[1].text.strip()
        price = columns[2].text.strip()
        speed = columns[3].text.strip()
        travel = columns[4].text.strip()
        cargo = columns[5].text.strip()
        wt = columns[6].text.strip()
        hull = columns[7].text.strip()
        shield = columns[8].text.strip()
        crew = columns[9].text.strip()
        dh = columns[10].text.strip()
        df = df.append({'Ship Name':ship_name, 'Steering':steering, 'Price':price, 'Speed':speed, 'Travel':travel, 'Cargo':cargo,'W/T':wt,'Hull':hull,'Shield':shield,'Crew':crew,'D/H':dh}, ignore_index=True)

print(df.head())