import os
from dotenv import load_dotenv
load_dotenv()

print("--- Testing Your Trip Agent Setup ---\n")

# Test 1: Groq (the AI brain)
try:
    from langchain_groq import ChatGroq
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.3)
    reply = llm.invoke("Say hello in exactly 3 words")
    print("✅ 1. Groq connected:", reply.content)
except Exception as e:
    print("❌ 1. Groq FAILED:", e)

# Test 2: Open-Meteo (weather - no key needed)
try:
    import requests
    r = requests.get("https://api.open-meteo.com/v1/forecast?latitude=15.3&longitude=74.1&current_weather=true", timeout=10)
    temp = r.json()["current_weather"]["temperature"]
    print(f"✅ 2. Open-Meteo connected (Goa temp: {temp}°C)")
except Exception as e:
    print("❌ 2. Open-Meteo FAILED:", e)

# Test 3: Frankfurter (currency - no key needed)
try:
    import requests
    r = requests.get("https://api.frankfurter.app/latest?from=USD&to=INR", timeout=10)
    rate = r.json()["rates"]["INR"]
    print(f"✅ 3. Frankfurter connected (1 USD = {rate} INR)")
except Exception as e:
    print("❌ 3. Frankfurter FAILED:", e)

# Test 4: OpenStreetMap via Nominatim (attractions - no key needed)
try:
    import requests
    r = requests.get(
        "https://nominatim.openstreetmap.org/search",
        params={"q": "tourist attractions in Goa", "format": "json", "limit": 3},
        headers={"User-Agent": "TripAgent/1.0 (learning project)"},
        timeout=30,
    )
    results = r.json()
    print(f"✅ 4. OpenStreetMap connected ({len(results)} attraction results)")
except Exception as e:
    print("❌ 4. OpenStreetMap FAILED:", e)

# Test 5: Tavily (web search + hotels)
try:
    from tavily import TavilyClient
    tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    result = tavily.search("best time to visit Goa")
    print(f"✅ 5. Tavily connected ({len(result['results'])} results)")
except Exception as e:
    print("❌ 5. Tavily FAILED:", e)

print("\n--- Test Complete ---")
