# Download World Bank population, GDP per capita and the country list into data/raw/.
# Run once from the repository root:  python scripts/fetch_worldbank.py
import os
import requests
import pandas as pd

WB = 'https://api.worldbank.org/v2'
RAW = 'data/raw'
os.makedirs(RAW, exist_ok=True)


def wb_indicator(code, name):
    """All countries, all years for one indicator -> DataFrame(iso3, year, name)."""
    out, page = [], 1
    while True:
        r = requests.get(f'{WB}/country/all/indicator/{code}',
                         params={'format': 'json', 'per_page': 20000, 'page': page})
        r.raise_for_status()
        meta, data = r.json()
        out += data
        if page >= meta['pages']:
            break
        page += 1
    return pd.DataFrame([{'iso3': d['countryiso3code'], 'year': int(d['date']), name: d['value']}
                         for d in out])


wb_indicator('SP.POP.TOTL', 'population').to_csv(f'{RAW}/population.csv', index=False)
wb_indicator('NY.GDP.PCAP.CD', 'gdp_pc').to_csv(f'{RAW}/gdp_pc.csv', index=False)

r = requests.get(f'{WB}/country', params={'format': 'json', 'per_page': 400})
r.raise_for_status()
countries = r.json()[1]
pd.DataFrame([{'iso3': d['id'], 'name': d['name'], 'region': d['region']['value']}
              for d in countries]).to_csv(f'{RAW}/wb_countries.csv', index=False)
print('saved population.csv, gdp_pc.csv, wb_countries.csv')
