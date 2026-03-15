import requests

def get_country(country):

    url = f"https://restcountries.com/v3.1/name/{country}"

    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()[0]

    return {
        "Country": data["name"]["common"],
        "Capital": data["capital"][0],
        "Region": data["region"],
        "Population": data["population"]
    }
