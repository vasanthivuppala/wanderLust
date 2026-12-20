"""Tools for the Travel Agent — each tool does ONE thing well."""
import os
import requests
from tavily import TavilyClient

TAVILY = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


def get_weather(city: str) -> str:
    """Get current weather for a city using Open-Meteo."""
    try:
        # Step 1: Find city coordinates via Nominatim
        geo = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params={"q": city, "format": "json", "limit": 1},
            headers={"User-Agent": "TripAgent/1.0"},
            timeout=15,
        ).json()
        if not geo:
            return f"Could not find city: {city}"
        lat, lon = geo[0]["lat"], geo[0]["lon"]

        # Step 2: Get weather
        r = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": lat, "longitude": lon,
                "current_weather": True,
                "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
                "timezone": "auto",
            },
            timeout=15,
        ).json()

        cur = r["current_weather"]
        daily = r["daily"]
        return (
            f"Weather in {city}: {cur['temperature']}°C, wind {cur['windspeed']} km/h. "
            f"Next 3 days: highs {daily['temperature_2m_max'][:3]}, "
            f"lows {daily['temperature_2m_min'][:3]}, "
            f"rain chances (mm): {daily['precipitation_sum'][:3]}"
        )
    except Exception as e:
        return f"Weather lookup failed: {e}"


def get_exchange_rate(from_currency: str, to_currency: str) -> str:
    """Convert currency using Frankfurter API."""
    try:
        r = requests.get(
            f"https://api.frankfurter.app/latest?from={from_currency}&to={to_currency}",
            timeout=15,
        ).json()
        if "rates" not in r:
            return f"Unsupported currency pair: {from_currency} -> {to_currency}"
        rate = r["rates"][to_currency]
        return f"1 {from_currency} = {rate} {to_currency} (rate from {r['date']})"
    except Exception as e:
        return f"Currency lookup failed: {e}"


def find_attractions(city: str) -> str:
    """Find tourist attractions in a city via OpenStreetMap Nominatim."""
    try:
        r = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params={"q": f"tourist attractions in {city}", "format": "json", "limit": 5},
            headers={"User-Agent": "TripAgent/1.0"},
            timeout=15,
        ).json()
        if not r:
            return f"No attractions found for {city} via map search."
        lines = [f"- {item['display_name']}" for item in r]
        return f"Attractions in {city}:\n" + "\n".join(lines)
    except Exception as e:
        return f"Attractions lookup failed: {e}"


def search_web(query: str) -> str:
    """Search the web for real-time info (hotels with prices, tips, etc)."""
    try:
        result = TAVILY.search(query=query, max_results=5)
        lines = []
        for item in result["results"]:
            lines.append(f"- {item['title']}: {item['content'][:300]}... (source: {item['url']})")
        return "\n".join(lines) if lines else "No results found."
    except Exception as e:
        return f"Web search failed: {e}"
