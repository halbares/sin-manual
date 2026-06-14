import requests
import json
from pathlib import Path
from datetime import datetime

API_KEY = "tu-api-key-aqui"  # Regístrate gratis en football-data.org
BASE_URL = "https://api.football-data.org/v4"
HEADERS = {"X-Auth-Token": API_KEY}
OUT = Path(__file__).parent.parent.parent / "docs" / "02-mundial" / "data.json"

FLAGS = {
    "Mexico": "🇲🇽", "South Korea": "🇰🇷", "South Africa": "🇿🇦", "Czech Republic": "🇨🇿",
    "Switzerland": "🇨🇭", "Canada": "🇨🇦", "Bosnia and Herzegovina": "🇧🇦", "Qatar": "🇶🇦",
    "Brazil": "🇧🇷", "Morocco": "🇲🇦", "Scotland": "🏴󠁧󠁢󠁳󠁣󠁴󠁿", "Haiti": "🇭🇹",
    "United States": "🇺🇸", "Turkey": "🇹🇷", "Paraguay": "🇵🇾", "Australia": "🇦🇺",
    "Germany": "🇩🇪", "Ivory Coast": "🇨🇮", "Ecuador": "🇪🇨", "Curaçao": "🇨🇼",
    "Netherlands": "🇳🇱", "Japan": "🇯🇵", "Sweden": "🇸🇪", "Tunisia": "🇹🇳",
    "Belgium": "🇧🇪", "Iran": "🇮🇷", "Egypt": "🇪🇬", "New Zealand": "🇳🇿",
    "Spain": "🇪🇸", "Uruguay": "🇺🇾", "Saudi Arabia": "🇸🇦", "Cape Verde": "🇨🇻",
    "France": "🇫🇷", "Norway": "🇳🇴", "Senegal": "🇸🇳", "Iraq": "🇮🇶",
    "Argentina": "🇦🇷", "Austria": "🇦🇹", "Algeria": "🇩🇿", "Jordan": "🇯🇴",
    "Portugal": "🇵🇹", "Colombia": "🇨🇴", "Uzbekistan": "🇺🇿", "DR Congo": "🇨🇩",
    "England": "🏴󠁧󠁢󠁥󠁮󠁧󠁿", "Croatia": "🇭🇷", "Ghana": "🇬🇭", "Panama": "🇵🇦",
}

def fetch(endpoint):
    r = requests.get(f"{BASE_URL}{endpoint}", headers=HEADERS, timeout=10)
    r.raise_for_status()
    return r.json()

def build_data():
    standings_raw = fetch("/competitions/WC/standings")
    scorers_raw = fetch("/competitions/WC/scorers?limit=10")

    grupos = []
    for s in standings_raw["standings"]:
        if s["type"] != "TOTAL":
            continue
        grupo = {
            "id": s["group"].replace("GROUP_", ""),
            "nombre": f"Grupo {s['group'].replace('GROUP_', '')}",
            "equipos": [
                {
                    "nombre": t["team"]["name"],
                    "bandera": FLAGS.get(t["team"]["name"], "🏳"),
                    "j": t["playedGames"],
                    "g": t["won"],
                    "e": t["draw"],
                    "p": t["lost"],
                    "gf": t["goalsFor"],
                    "gc": t["goalsAgainst"],
                    "pts": t["points"],
                }
                for t in s["table"]
            ],
        }
        grupos.append(grupo)

    goleadores = [
        {
            "nombre": s["player"]["name"],
            "bandera": FLAGS.get(s["team"]["name"], "🏳"),
            "seleccion": s["team"]["name"],
            "goles": s["goals"],
            "asistencias": s.get("assists") or 0,
        }
        for s in scorers_raw["scorers"]
    ]

    return {
        "competition": "FIFA World Cup 2026",
        "updated": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "grupos": grupos,
        "goleadores": goleadores,
    }

if __name__ == "__main__":
    data = build_data()
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2))
    print(f"Guardado: {OUT}")
    print(f"Grupos: {len(data['grupos'])} | Goleadores: {len(data['goleadores'])}")
