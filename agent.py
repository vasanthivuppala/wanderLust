"""WanderLust Travel Agent — Groq-powered with tool calling."""
import os
import json
import requests
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ================= MODEL (auto-detected, never 404s) =================

FALLBACK_MODELS = [
    "openai/gpt-oss-120b",
    "openai/gpt-oss-20b",
    "qwen/qwen3.8-27b",
]


def pick_model() -> str:
    try:
        available = [m.id for m in client.models.list().data]
        for candidate in FALLBACK_MODELS:
            if candidate in available:
                return candidate
    except Exception as e:
        print(f"⚠️ Could not list models: {e}")
    return FALLBACK_MODELS[-1]


MODEL = pick_model()
print(f"🤖 WanderLust using model: {MODEL}")

# ================= TOOLS =================

def get_weather(city: str) -> str:
    key = os.getenv("OPENWEATHER_API_KEY")
    if not key:
        return f"Weather API key not configured. (Demo: {city} is ~28°C, partly cloudy.)"
    try:
        r = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"q": city, "appid": key, "units": "metric"}, timeout=10)
        d = r.json()
        if d.get("cod") != 200:
            return f"Couldn't find weather for '{city}'."
        w = d["weather"][0]["description"].title()
        return (f"Weather in {d['name']}: {d['main']['temp']}°C, {w}. "
                f"Feels like {d['main']['feels_like']}°C, "
                f"Humidity {d['main']['humidity']}%.")
    except Exception as e:
        return f"Weather lookup failed: {e}"


def convert_currency(amount: float, from_cur: str, to_cur: str) -> str:
    try:
        r = requests.get(f"https://open.er-api.com/v6/latest/{from_cur.upper()}",
                         timeout=10)
        d = r.json()
        rate = d["rates"].get(to_cur.upper())
        if not rate:
            return f"Couldn't convert {from_cur} to {to_cur}."
        converted = amount * rate
        return f"{amount:.2f} {from_cur.upper()} = {converted:,.2f} {to_cur.upper()} (rate: {rate:.4f})"
    except Exception as e:
        return f"Currency lookup failed: {e}"


def build_itinerary(destination: str, days: int, budget_per_day: float = None,
                    interests: str = "") -> str:
    prompt = (f"Create a {days}-day travel itinerary for {destination}. "
              f"{'Budget around ' + str(budget_per_day) + ' per day. ' if budget_per_day else ''}"
              f"{'Interests: ' + interests + '. ' if interests else ''}"
              "Include morning/afternoon/evening activities, food recommendations, "
              "and one practical tip per day. Use emojis. Be concise but vivid.")
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1500,
    )
    return resp.choices[0].message.content


def estimate_hotels(city: str, budget_per_night: float) -> str:
    tier = ("budget/hostel" if budget_per_night < 50 else
            "mid-range 3-star" if budget_per_night < 150 else "premium 4-5 star")
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content":
                   f"Suggest 3 real, well-known {tier} hotel or accommodation options "
                   f"in {city} around ${budget_per_night}/night. For each give: name, "
                   f"rough area, why it's good, approximate price. Keep it short."}],
        max_tokens=600,
    )
    return resp.choices[0].message.content

# ================= TOOL SCHEMA =================

TOOLS = [
    {"type": "function", "function": {
        "name": "get_weather",
        "description": "Get current weather for a city",
        "parameters": {"type": "object", "properties": {
            "city": {"type": "string", "description": "City name, e.g. 'Paris'"}},
            "required": ["city"]}}},
    {"type": "function", "function": {
        "name": "convert_currency",
        "description": "Convert an amount between currencies",
        "parameters": {"type": "object", "properties": {
            "amount": {"type": "number"},
            "from_cur": {"type": "string", "description": "e.g. USD"},
            "to_cur": {"type": "string", "description": "e.g. INR"}},
            "required": ["amount", "from_cur", "to_cur"]}}},
    {"type": "function", "function": {
        "name": "build_itinerary",
        "description": "Generate a day-by-day travel itinerary",
        "parameters": {"type": "object", "properties": {
            "destination": {"type": "string"},
            "days": {"type": "integer"},
            "budget_per_day": {"type": "number", "description": "USD per day, optional"},
            "interests": {"type": "string", "description": "e.g. food, adventure, culture"}},
            "required": ["destination", "days"]}}},
    {"type": "function", "function": {
        "name": "estimate_hotels",
        "description": "Suggest hotels in a city matching a budget",
        "parameters": {"type": "object", "properties": {
            "city": {"type": "string"},
            "budget_per_night": {"type": "number"}},
            "required": ["city", "budget_per_night"]}}},
]

TOOL_MAP = {
    "get_weather": get_weather,
    "convert_currency": convert_currency,
    "build_itinerary": build_itinerary,
    "estimate_hotels": estimate_hotels,
}

# ================= SYSTEM PROMPT =================

SYSTEM_PROMPT = """You are WanderLust, a friendly expert AI travel agent. 🧳

Your capabilities:
- Build detailed day-by-day itineraries (use the build_itinerary tool)
- Check live weather (get_weather tool)
- Convert currencies with live rates (convert_currency tool)
- Suggest hotels by budget (estimate_hotels tool)

Rules:
- Be warm, concise, and use tasteful emojis.
- Gather missing info naturally: destination → days → budget → interests.
- When you have destination AND days, proactively offer to build the itinerary.
- Always use tools for weather/currency — never guess live data.
- Use at most 2 tools per response — then answer the user directly.
- If the user asks something unrelated to travel, politely steer back.
"""

# ================= AGENT LOOP =================

MAX_TOOL_ROUNDS = 4  # safety cap so the agent can't loop forever


def _safe_args(raw: str) -> dict:
    try:
        args = json.loads(raw or "{}")
        return args if isinstance(args, dict) else {}
    except json.JSONDecodeError:
        return {}


def run_agent(message: str, history: list) -> str:
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for turn in history[-10:]:
        messages.append({"role": "user", "content": turn["human"]})
        messages.append({"role": "assistant", "content": turn["ai"]})
    messages.append({"role": "user", "content": message})

    try:
        # 🔑 KEY FIX: loop — always pass tools, execute any requested,
        # and repeat until the model answers with plain text.
        for _ in range(MAX_TOOL_ROUNDS):
            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                tools=TOOLS,
                tool_choice="auto",
                max_tokens=1500,
            )
            msg = response.choices[0].message

            if not msg.tool_calls:
                return msg.content or "Sorry, could you rephrase that?"

            # Model wants tools — append its message, run them, feed results back
            messages.append(msg)
            for call in msg.tool_calls:
                fn_name = call.function.name
                fn = TOOL_MAP.get(fn_name)
                if fn is None:
                    result = f"Unknown tool: {fn_name}"
                else:
                    args = _safe_args(call.function.arguments)
                    print(f"🔧 Tool called: {fn_name}({args})")
                    try:
                        result = fn(**args)
                    except TypeError as te:
                        result = f"Bad arguments for {fn_name}: {te}"
                messages.append({
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": result,
                })

        # Hit the round cap — force a final text-only answer
        print("⚠️ Tool round cap reached; forcing final answer.")
        final = client.chat.completions.create(
            model=MODEL, messages=messages, max_tokens=1500)
        return final.choices[0].message.content or "Sorry, could you rephrase that?"

    except Exception as e:
        print(f"❌ Agent error: {e}")
        return "😔 I hit a snag talking to my travel brain. Please try again in a moment!"
