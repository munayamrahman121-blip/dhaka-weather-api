# Session Plan: Dhaka Weather Console App (API + `requests`)
## Batch 13 — 90 minutes (70 min class + 20 min open Q&A)

## Goal
By the end, students can call a real web API from Python, read the JSON that comes back,
and "play with the data" (navigate, group, summarize, save). The finished product is a
choice-based console app that shows Dhaka's weather.

## Before the class (send to students 1–2 days ahead)
1. Create a free account at openweathermap.org and copy the **API key**.
   **New keys can take a while to activate (sometimes a couple of hours), so students must do this early.**
   If a student's key is not active in class, they follow along on your screen.
2. Install the library: `pip install requests` (they know pip from Module 11).
3. Do not share or screenshot keys, and never commit them to GitHub.

**Your own prep:** have a working key, run `weather_app.py` once, keep a browser tab open
with a sample URL (below), and save one real JSON response to a file as a backup in case Wi-Fi fails.

## What students already know (so we reuse it)
Functions, dict/list, loops, `csv`, `datetime`, `pip`, modules.
**Not yet taught:** OOP, `try/except`. So the app uses only `if` checks on `status_code`.

---

## Timeline

| Time | Block | What you do |
|---|---|---|
| 0–5 | **Hook** | Run the finished app. Ask: "Where does this data come from?" |
| 5–12 | **API concepts** | Restaurant analogy; URL + parameters; status codes; JSON |
| 12–22 | **Browser and REPL** | Paste the URL in the browser, then `requests.get` in the Python shell |
| 22–36 | **Build 1: fetch + current weather** | `fetch_json()` returning a tuple, `show_current()` (option 1) |
| 36–46 | **Build 2: forecast + next 24 hours** | List of 40 dicts, UTC vs local time trap (option 2) |
| 46–58 | **Build 3: daily summary** | Group-by with a dict; min / max / average per day (option 3) |
| 58–66 | **Build 4: CSV save + menu loop** | Reuse `csv.DictWriter`, wire up the menu (option 4, exit 5) |
| 66–70 | **Recap + exit ticket** | One-minute summary; 3 questions below |
| **70–90** | **Open Q&A (20 min)** | Students ask anything; use the prepared questions if it's quiet |

> Tip for the Q&A block: during the class, keep a **"Parking Lot"** on the board.
> When a question would derail the flow, write it there and answer it in the Q&A block.

---

## Block details

### 0–5 · Hook
Run the finished app and pick option 3 (daily summary) live.
Ask: *"Which part do you think is Python and which part is Dhaka's actual weather station?"*

### 5–12 · API concepts (draw on the board)
```
Our Python program  --request (URL + params)-->  OpenWeather server
                    <--response (JSON + status)--
```
- **API** = a menu a server offers; you order with a URL, it replies with data
- **Endpoint** = which dish: `/weather` (now), `/forecast` (5 days)
- **Parameters** = your order details: `lat`, `lon`, `appid` (key), `units`
- **Status codes**: `200` OK · `401` bad key · `404` not found · `429` too many requests
- **JSON** = text that looks exactly like Python dicts and lists

**Poll:** "Which status code do you expect if I mistype the key?" (show hands for 200/401/404)

### 12–22 · Browser, then REPL
Browser (shows that an API is "just a URL"):
```
https://api.openweathermap.org/data/2.5/weather?lat=23.8103&lon=90.4125&units=metric&appid=YOUR_KEY
```
Python shell (type it live):
```python
import requests
r = requests.get("https://api.openweathermap.org/data/2.5/weather",
                 params={"lat": 23.8103, "lon": 90.4125, "units": "metric", "appid": KEY})
r.status_code        # 200
data = r.json()      # now it's a dict!
type(data)           # <class 'dict'>
data.keys()
```
**Prediction exercise:** before printing `data["main"]`, ask "What type do you think it is?"
Then explore the structure with a pretty print:
```python
import json
print(json.dumps(data, indent=2))
```
Let students find where the temperature lives: `data["main"]["temp"]`. Point out that
`data["weather"]` is a **list** containing a dict, so we need `data["weather"][0]["description"]`.

### 22–36 · Build 1: `fetch_json` and `show_current`
Teach **one function that talks to the internet**, which returns a tuple `(ok, data_or_message)`:
```python
def fetch_json(endpoint, api_key):
    ...
    if response.status_code == 200:
        return True, response.json()
    return False, "Error ..."
```
Callers unpack it: `ok, data = fetch_json(...)` then `if not ok: print(data); return`.

Why this design? Without `try/except`, we check `status_code` with plain `if`. Separating
"fetching" from "showing" means every feature reuses the same function.

### 36–46 · Build 2: forecast and the time zone trap
- `/forecast` returns `data["list"]`: a list of **40 dicts**, one per 3 hours
- Slice the first 8 (`slots[:8]`) = next 24 hours. Ask *"why 8?"* (8 × 3 hours)
- **The trap:** the API's `dt_txt` is UTC, but Dhaka is UTC+6. Ask *"Why does it say 12:00 when it's evening here?"*
  We fix it with `data["city"]["timezone"]` (in seconds) and `datetime.fromtimestamp(..., tz=...)`

### 46–58 · Build 3: daily summary (playing with the data)
Group the 40 slots by day with a dict of lists:
```python
days = {}
for slot in slots:
    day = slot["local"][:10]
    if day not in days:
        days[day] = []
    days[day].append(slot)
```
Then for each day: `min(temps)`, `max(temps)`, `sum(temps) / len(temps)`, `max(rain chances)`.

**Live challenge (3 min):** "Print the number of slots in each day. Why does the first and last day have fewer than 8?"
**Stretch question:** "How would you find the windiest slot?" (`slot["wind"]["speed"]`)

### 58–66 · Build 4: CSV and menu loop
The menu loop only calls functions (same pattern as the notes app). Save the forecast to
`dhaka_forecast.csv` with `csv.DictWriter`, then open it in Excel/Sheets: **API data → file → spreadsheet**.

### 66–70 · Recap and exit ticket
Ask the class (answer in chat or by hand):
1. Which status code means "wrong API key"?
2. `data["weather"][0]["description"]`: why is there a `[0]`?
3. Why do we convert the times instead of printing `dt_txt`?

---

## What the finished app does

```
===== DHAKA WEATHER =====
1. Current weather
2. Next 24 hours
3. 5-day daily summary
4. Save forecast to CSV
5. Exit
```

## Q&A block: prepared questions (use if the room is quiet)
1. "What happens if I'm offline?" → The program crashes with a connection error. Handling that properly needs `try/except`, which is coming in the exception handling module. Good motivation!
2. "Can I check another city?" → Yes: change `lat`/`lon`, or use the `q=Chittagong,BD` parameter on the weather endpoint.
3. "Why is the API key not hardcoded?" → Keys leak when code is shared. We read it from an environment variable, or ask for it.
4. "Is there a limit?" → Yes, free plans have per-minute limits (check your account page). That's the `429` code.
5. "What other APIs can we use?" → Exchange rates, public holidays, prayer times, jokes. The workflow is always the same: **URL → params → status → JSON → data**.

## Take-home challenges
1. Add a **city menu** (Dhaka, Chattogram, Sylhet, Khulna) using a dict of coordinates
2. Show only **tomorrow's** forecast
3. Find the **hottest** and **coldest** slot with `max`/`min` and a `lambda` key
4. Add a "should I carry an umbrella?" answer using `filter`
5. Print a text bar chart of temperatures, such as `24.0 ####`

## Common problems on the day
| Symptom | Cause | Fix |
|---|---|---|
| `Error 401` | Key not yet active or typo | Wait; re-copy the key without spaces |
| `ModuleNotFoundError: requests` | Not installed | `pip install requests` |
| `KeyError` | Wrong key path in the JSON | Print the JSON and trace the path |
| Crash with connection error | No internet | Expected; check Wi-Fi (try/except comes later) |
| Times look 6 hours off | Used `dt_txt` (UTC) | Use the converted `local` field |