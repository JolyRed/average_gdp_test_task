import src.data as data
from .registry import register


@register("average-gdp")
def generate(files):
    rows = []
    for country, avg in data.average_gdp_by_country(files):
        rows.append({"country": country, "average_gdp": avg})
    return rows
