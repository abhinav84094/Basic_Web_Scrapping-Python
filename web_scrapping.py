import requests
from bs4 import BeautifulSoup
import csv

# Target URL (example: Wikipedia's list of countries by population)
URL = "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population"

# Send HTTP request
headers = {'User-Agent': 'Mozilla/5.0'}  # Some sites require user-agent
try:
    response = requests.get(URL, headers=headers)
    response.raise_for_status()  # Raise error for bad status codes
except requests.exceptions.RequestException as e:
    print(f"Error fetching the page: {e}")
    exit()

# Parse HTML content
soup = BeautifulSoup(response.text, 'html.parser')

# Find the table with population data
table = soup.find('table', {'class': 'wikitable'})

# Extract data
countries_data = []
for row in table.find_all('tr')[1:]:  # Skip header row
    columns = row.find_all('td')
    if len(columns) >= 2:
        country = columns[0].text.strip()
        population = columns[1].text.strip()
        countries_data.append([country, population])

# Save to CSV
with open('countries_population.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Country', 'Population'])  # Header
    writer.writerows(countries_data)

print(f"Successfully scraped {len(countries_data)} countries. Data saved to countries_population.csv")