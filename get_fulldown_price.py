import json
import re

class SetEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, set):
            return list(obj)
        return json.JSONEncoder.default(self, obj)

def levenshtein_distance(s1, s2):
    if len(s1) < len(s2):
        return levenshtein_distance(s2, s1)

    if len(s2) == 0:
        return len(s1)

    previous_row = range(len(s2) + 1)
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row
    
    return previous_row[-1]

def find_best_match(query, choices, threshold=3):
    """Finds the best match for a query from a list of choices using Levenshtein distance."""
    best_match = None
    min_distance = float('inf')
    normalized_query = normalize_and_clean(query)

    for choice in choices:
        normalized_choice = normalize_and_clean(choice)
        distance = levenshtein_distance(normalized_query, normalized_choice)
        if distance < min_distance:
            min_distance = distance
            best_match = choice
    
    if min_distance <= threshold:
        return best_match
    return None

PRICING_DATA = {
    "Shuwaikh Administrative": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Shuwaikh Residential": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Shuwaikh Medical": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Shuwaikh Port": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Shuwaikh Industrial": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Shuwaikh Educational": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Adailiya": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Mirqab": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Sharq": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Dasman": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Shamiya": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Nuzha": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Kaifan": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Abdullah Al Salem": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Faiha": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Dasma": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Daiya": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Bnied Al-Gar": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Shaab": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Shaab Al Bahry": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Rawda": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Maidan Hawally": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Jabriya": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Shuhada": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Zahra": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Salam": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Hateen": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Al Siddeeq": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Yarmouk": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Khaldiya": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Andalous": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 20},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Al Ardiya": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Firdous": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 20},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Rabia": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Abu Hasaniya": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15}
    ],
    "Al Rai": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Rigai": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Granada": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 25}
    ],
    "Abraq Khaitan": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Jeleeb Al Shuyoukh": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Sabah Al Nasser": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Al Dajeej": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Abdullah Al Mubarak Al Sabah": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Sulaibiya": [
        {"to": "Kuwait", "price": 20},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 20},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 20}
    ],
    "Qairawan": [
        {"to": "Kuwait", "price": 20},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 25},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 20}
    ],
    "Sulaibikhat": [
        {"to": "Kuwait", "price": 20},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 25}
    ],
    "Doha": [
        {"to": "Kuwait", "price": 20},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 20},
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Mubarak Al Kabeer", "price": 30}
    ],
    "Jaber Al Ahmad": [
        {"to": "Kuwait", "price": 20},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 35},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 20}
    ],
    "Sabah Al Salem": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15}
    ],
    "Mishref": [
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Dahar": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 20}
    ],
    "Eqaila": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 20}
    ],
    "Mahboula": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 20}
    ],
    "Hadiya": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 20}
    ],
    "Abu Halifa": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 25},
        {"to": "Hawalli", "price": 20}
    ],
    "Mangaf": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 25},
        {"to": "Hawalli", "price": 20}
    ],
    "Fahad Al Ahmad": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 25},
        {"to": "Hawalli", "price": 20}
    ],
    "Sabahiyah": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 25},
        {"to": "Hawalli", "price": 20}
    ],
    "Fahaheel": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 25},
        {"to": "Farwaniyah", "price": 30},
        {"to": "Hawalli", "price": 25}
    ],
    "Jaber Al Ali": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 20}
    ],
    "Mina Abd Allah": [
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 20},
        {"to": "Jahra", "price": 40},
        {"to": "Kuwait", "price": 30},
        {"to": "Farwaniyah", "price": 35},
        {"to": "Hawalli", "price": 30}
    ],
    "Om Alhaiman (Ali Sabah Al Salem)": [
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 25},
        {"to": "Jahra", "price": 40},
        {"to": "Kuwait", "price": 30},
        {"to": "Farwaniyah", "price": 35},
        {"to": "Hawalli", "price": 30}
    ],
    "Al Julaia'a": [
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak Al Kabeer", "price": 30},
        {"to": "Jahra", "price": 45},
        {"to": "Kuwait", "price": 35},
        {"to": "Farwaniyah", "price": 40},
        {"to": "Hawalli", "price": 35}
    ],
    "Al Zour": [
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak Al Kabeer", "price": 30},
        {"to": "Jahra", "price": 45},
        {"to": "Kuwait", "price": 35},
        {"to": "Farwaniyah", "price": 40},
        {"to": "Hawalli", "price": 35}
    ],
    "Al Khiran": [
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak Al Kabeer", "price": 30},
        {"to": "Jahra", "price": 45},
        {"to": "Kuwait", "price": 35},
        {"to": "Farwaniyah", "price": 40},
        {"to": "Hawalli", "price": 35}
    ],
    "Al Nuwaiseeb": [
        {"to": "Al Ahmadi", "price": 40},
        {"to": "Mubarak Al Kabeer", "price": 40},
        {"to": "Jahra", "price": 55},
        {"to": "Kuwait", "price": 45},
        {"to": "Farwaniyah", "price": 50},
        {"to": "Hawalli", "price": 45}
    ],
    "Sabah Al Ahmad": [
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak Al Kabeer", "price": 30},
        {"to": "Jahra", "price": 45},
        {"to": "Kuwait", "price": 35},
        {"to": "Farwaniyah", "price": 40},
        {"to": "Hawalli", "price": 35}
    ],
    "Al Masayel": [
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15}
    ],
    "Messila": [
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15}
    ],
    "Fnaitees": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15}
    ],
    "Al Qusour": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15}
    ],
    "Qurain": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15}
    ],
    "Abu Fatira": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15}
    ],
    "Fintas": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 20}
    ],
    "Ishbiliya": [
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Jahra", "price": 25},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 20}
    ],
    "Rehab": [
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "West Abdullah Almubarak": [
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Mubarak Al Kabeer", "price": 35},
        {"to": "Jahra", "price": 25},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 20}
    ],
    "Bnaider": [
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak Al Kabeer", "price": 30},
        {"to": "Jahra", "price": 45},
        {"to": "Kuwait", "price": 35},
        {"to": "Farwaniyah", "price": 40},
        {"to": "Hawalli", "price": 35}
    ],
    "Sabhan": [
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15}
    ],
    "Qadsiya": [
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Salmiya": [
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15}
    ],
    "Bayan": [
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "Salwa": [
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15}
    ],
    "Rumaithiya": [
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15}
    ],
    "Mubarak Al-Abdullah (West Mishref)": [
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 30},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15}
    ],
    "North West Al Sulaibikhat": [
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak Al Kabeer", "price": 35},
        {"to": "Jahra", "price": 25},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 20}
    ],
    "Al Dubaiya": [
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Kuwait", "price": 30},
        {"to": "Mubarak Al Kabeer", "price": 25},
        {"to": "Jahra", "price": 40},
        {"to": "Farwaniyah", "price": 35},
        {"to": "Hawalli", "price": 30}
    ],
    "Nahdha": [
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak Al Kabeer", "price": 30},
        {"to": "Jahra", "price": 25},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 20}
    ],
    "Omariya": [
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Kuwait", "price": 15}
    ],
    "Adan": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15},
        {"to": "Kuwait", "price": 15}
    ],
    "Hawally": [
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Kuwait", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "South Sabahiya": [
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Farwaniyah", "price": 30},
        {"to": "Hawalli", "price": 25},
        {"to": "Kuwait", "price": 25},
        {"to": "Al Ahmadi", "price": 15}
    ],
    "Al Ahmadi": [
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 25},
        {"to": "Farwaniyah", "price": 30},
        {"to": "Hawalli", "price": 25},
        {"to": "Al Ahmadi", "price": 15}
    ],
    "West Abu Fatira Al Herafia": [
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Farwaniyah", "price": 25},
        {"to": "Hawalli", "price": 15},
        {"to": "Kuwait", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Al Ahmadi", "price": 15}
    ],
    "Al Wafra": [
        {"to": "Kuwait", "price": 40},
        {"to": "Mubarak Al Kabeer", "price": 35},
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Jahra", "price": 60},
        {"to": "Farwaniyah", "price": 45},
        {"to": "Hawalli", "price": 40}
    ],
    "Kuwait City": [
        {"to": "Jahra", "price": 30},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Kuwait", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15}
    ],
    "Herafi Ardiya": [
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 25}
    ],
    "Old Jahra": [
        {"to": "Jahra", "price": 25},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Hawalli", "price": 25},
        {"to": "Kuwait", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 35}
    ],
    "Saad Al Abdullah": [
        {"to": "Jahra", "price": 25},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 30},
        {"to": "Al Ahmadi", "price": 35}
    ],
    "Mubarak Al Kabeer": [
        {"to": "Mubarak Al Kabeer", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 35},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 15}
    ],
    "Al Farwaniyah": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Jahra", "price": 25},
        {"to": "Kuwait", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15}
    ],
    "Al Shadadiya": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Jahra", "price": 25},
        {"to": "Kuwait", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 20}
    ],
    "Surra": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Jahra", "price": 30},
        {"to": "Kuwait", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15}
    ],
    "Al Bidea": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 25},
        {"to": "Kuwait", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15}
    ],
    "Mansouriya": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 25},
        {"to": "Kuwait", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15}
    ],
    "Qortuba": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 30},
        {"to": "Kuwait", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15}
    ],
    "Al Khiran Residential": [
        {"to": "Farwaniyah", "price": 40},
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Hawalli", "price": 35},
        {"to": "Jahra", "price": 45},
        {"to": "Kuwait", "price": 35},
        {"to": "Mubarak Al Kabeer", "price": 30}
    ],
    "Sheikh Jaber Al-Ahmad Al-Sabah Bridge 1": [
        {"to": "Farwaniyah", "price": 40},
        {"to": "Hawalli", "price": 35},
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Jahra", "price": 30},
        {"to": "Kuwait", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 25}
    ],
    "Abdali": [
        {"to": "Farwaniyah", "price": 45},
        {"to": "Hawalli", "price": 45},
        {"to": "Al Ahmadi", "price": 55},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 45},
        {"to": "Mubarak Al Kabeer", "price": 50}
    ],
    "Kabd": [
        {"to": "Farwaniyah", "price": 25},
        {"to": "Hawalli", "price": 25},
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Jahra", "price": 30},
        {"to": "Mubarak Al Kabeer", "price": 30},
        {"to": "Kuwait", "price": 25}
    ],
    "South Abdullah Al-Mubarak": [
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 20},
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Kuwait", "price": 20},
        {"to": "Jahra", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 30}
    ],
    "Qasr": [
        {"to": "Farwaniyah", "price": 20},
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Hawalli", "price": 25},
        {"to": "Kuwait", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 35},
        {"to": "Jahra", "price": 25}
    ],
    "Naeem": [
        {"to": "Farwaniyah", "price": 20},
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Hawalli", "price": 25},
        {"to": "Kuwait", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 35},
        {"to": "Jahra", "price": 25}
    ],
    "Waha": [
        {"to": "Farwaniyah", "price": 20},
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Hawalli", "price": 25},
        {"to": "Kuwait", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 35},
        {"to": "Jahra", "price": 25}
    ],
    "Oyoun": [
        {"to": "Farwaniyah", "price": 20},
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Hawalli", "price": 25},
        {"to": "Kuwait", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 35},
        {"to": "Jahra", "price": 25}
    ],
    "Naseem": [
        {"to": "Farwaniyah", "price": 20},
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Hawalli", "price": 25},
        {"to": "Kuwait", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 35},
        {"to": "Jahra", "price": 25}
    ],
    "Taima": [
        {"to": "Farwaniyah", "price": 20},
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Hawalli", "price": 25},
        {"to": "Kuwait", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 35},
        {"to": "Jahra", "price": 25}
    ],
    "Salhiyah": [
        {"to": "Hawalli", "price": 15},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Mubarak Al Kabeer", "price": 15},
        {"to": "Kuwait", "price": 15}
    ],
    "Sheikh Jaber Al-Ahmad Al-Sabah Bridge 2": [
        {"to": "Al Ahmadi", "price": 40},
        {"to": "Farwaniyah", "price": 35},
        {"to": "Hawalli", "price": 35},
        {"to": "Jahra", "price": 40},
        {"to": "Kuwait", "price": 35},
        {"to": "Mubarak Al Kabeer", "price": 40}
    ],
    "Sheikh Jaber Al-Ahmad Al-Sabah Bridge 3": [
        {"to": "Al Ahmadi", "price": 45},
        {"to": "Farwaniyah", "price": 35},
        {"to": "Hawalli", "price": 35},
        {"to": "Jahra", "price": 45},
        {"to": "Kuwait", "price": 35},
        {"to": "Mubarak Al Kabeer", "price": 45}
    ],
    "Qibla": [
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Chalet", "price": 35},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 25},
        {"to": "Kuwait", "price": 15},
        {"to": "Mubarak Al Kabeer", "price": 15}
    ],
    "Riqqa": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Chalet", "price": 30},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 20},
        {"to": "Jahra", "price": 35},
        {"to": "Kuwait", "price": 20},
        {"to": "Mubarak Al Kabeer", "price": 15}
    ]
}

def normalize_and_clean(text):
    """Converts to lowercase and removes spaces, hyphens, and other non-alphanumeric characters."""
    return re.sub(r'[^a-z0-9]', '', text.lower())

def main(from_area, to_area):
    """
    Calculates the towing price based on the starting and ending locations.
    Args:
        from_area (str): The starting location.
        to_area (str): The destination location.
    Returns:
        dict: A dictionary containing the price or an error message.
    """
    available_locations = list(PRICING_DATA.keys())
    best_from_match = find_best_match(from_area, available_locations)

    if best_from_match:
        destinations = PRICING_DATA[best_from_match]
        destination_names = [d['to'] for d in destinations]
        best_to_match = find_best_match(to_area, destination_names)

        if best_to_match:
            for dest in destinations:
                if dest['to'] == best_to_match:
                    return {'result': str(dest['price'])}
    
    return {'result': "Price not found for the given route."}
