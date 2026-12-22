"""Pre-filled ITA Matrix links: exact dates, economy, one adult, no stopover over 3 hours in either direction."""
import base64, json
def link(o, d, a, b):
    s = {"type": "round-trip", "slices": [{"origin": [o], "dest": [d], "ext": "MAXCONNECT 3:00", "extRet": "MAXCONNECT 3:00", "dates": {"searchDateType": "specific", "departureDate": a, "departureDateType": "depart", "departureDateModifier": "0", "departureDatePreferredTimes": [], "returnDate": b, "returnDateType": "depart", "returnDateModifier": "0", "returnDatePreferredTimes": []}}],
         "options": {"cabin": "COACH", "stops": "-1", "extraStops": "1", "allowAirportChanges": "true", "showOnlyAvailable": "true"}, "pax": {"adults": "1"}}
    return "https://matrix.itasoftware.com/flights?search=" + base64.b64encode(json.dumps(s, separators=(",", ":")).encode()).decode()
