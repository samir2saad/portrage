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

PRICING_DATA = {
    "Abdali": [
        {"to": "Farwaniyah", "price": 40},
        {"to": "Hawalli", "price": 40},
        {"to": "Kuwait", "price": 40},
        {"to": "Mubarak AlKabeer", "price": 45},
        {"to": "Al Ahmadi", "price": 50}
    ],
    "Abdullah Al Mubarak Al Sabah": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 20}
    ],
    "Abdullah Al Salem": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Abraq Khaitan": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 20}
    ],
    "Abu Fatira": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Abu Halifa": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Jahra", "price": 30}
    ],
    "Abu Hasaniya": [
        {"to": "Kuwait", "price": 12},
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Adailiya": [
        {"to": "Kuwait", "price": 12},
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Jahra", "price": 25}
    ],
    "Adan": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Al Ahmadi": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 20},
        {"to": "Hawalli", "price": 20},
        {"to": "Farwaniyah", "price": 25},
        {"to": "Jahra", "price": 30}
    ],
    "Al Ardiya": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Al Bidea": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 20}
    ],
    "Al Dajeej": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 20}
    ],
    "Al Dubaiya": [
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak AlKabeer", "price": 20},
        {"to": "Kuwait", "price": 25},
        {"to": "Hawalli", "price": 25},
        {"to": "Farwaniyah", "price": 30},
        {"to": "Jahra", "price": 35}
    ],
    "Al Farwaniyah": [
        {"to": "Hawalli", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Al Julaia'a": [
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak AlKabeer", "price": 25},
        {"to": "Kuwait", "price": 30},
        {"to": "Hawalli", "price": 30},
        {"to": "Farwaniyah", "price": 35},
        {"to": "Jahra", "price": 40}
    ],
    "Al Khiran": [
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak AlKabeer", "price": 25},
        {"to": "Kuwait", "price": 30},
        {"to": "Hawalli", "price": 30},
        {"to": "Farwaniyah", "price": 35},
        {"to": "Jahra", "price": 40}
    ],
    "Al Khiran Residential": [
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak AlKabeer", "price": 25},
        {"to": "Hawalli", "price": 30},
        {"to": "Kuwait", "price": 30},
        {"to": "Farwaniyah", "price": 35},
        {"to": "Jahra", "price": 40}
    ],
    "Al Masayel": [
        {"to": "Kuwait", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Al Nuwaiseeb": [
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Mubarak AlKabeer", "price": 35},
        {"to": "Kuwait", "price": 40},
        {"to": "Hawalli", "price": 40},
        {"to": "Farwaniyah", "price": 45},
        {"to": "Jahra", "price": 50}
    ],
    "Al Qusour": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Al Rai": [
        {"to": "Kuwait", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Al Shadadiya": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Al Siddeeq": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Al Wafra": [
        {"to": "Mubarak AlKabeer", "price": 30},
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Kuwait", "price": 35},
        {"to": "Hawalli", "price": 35},
        {"to": "Farwaniyah", "price": 40},
        {"to": "Jahra", "price": 55}
    ],
    "Al Zour": [
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak AlKabeer", "price": 25},
        {"to": "Kuwait", "price": 30},
        {"to": "Hawalli", "price": 30},
        {"to": "Farwaniyah", "price": 35},
        {"to": "Jahra", "price": 40}
    ],
    "Andalous": [
        {"to": "Kuwait", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Bayan": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Bnaider": [
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak AlKabeer", "price": 25},
        {"to": "Kuwait", "price": 30},
        {"to": "Hawalli", "price": 30},
        {"to": "Farwaniyah", "price": 35},
        {"to": "Jahra", "price": 40}
    ],
    "Bnied AlGar": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Dahar": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Daiya": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15}
    ],
    "Dasma": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 20}
    ],
    "Dasman": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 20}
    ],
    "Doha": [
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 20},
        {"to": "Mubarak AlKabeer", "price": 25},
        {"to": "Al Ahmadi", "price": 30}
    ],
    "Eqaila": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Fahad Al Ahmad": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Jahra", "price": 30}
    ],
    "Fahaheel": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 20},
        {"to": "Hawalli", "price": 20},
        {"to": "Farwaniyah", "price": 25},
        {"to": "Jahra", "price": 30}
    ],
    "Faiha": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Fintas": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Firdous": [
        {"to": "Kuwait", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Fnaitees": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Granada": [
        {"to": "Kuwait", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20},
        {"to": "Mubarak AlKabeer", "price": 20}
    ],
    "Hadiya": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Hateen": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Hawally": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Herafi Ardiya": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Jahra", "price": 20},
        {"to": "Al Ahmadi", "price": 20}
    ],
    "Ishbiliya": [
        {"to": "Kuwait", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Jaber Al Ahmad": [
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20},
        {"to": "Mubarak AlKabeer", "price": 30}
    ],
    "Jaber Al Ali": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Jabriya": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Jeleeb Al Shuyoukh": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Kabd": [
        {"to": "Farwaniyah", "price": 20},
        {"to": "Hawalli", "price": 20},
        {"to": "Kuwait", "price": 20},
        {"to": "Jahra", "price": 25},
        {"to": "Mubarak AlKabeer", "price": 25},
        {"to": "Al Ahmadi", "price": 30}
    ],
    "Kaifan": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 20}
    ],
    "Khaldiya": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 20}
    ],
    "Kuwait City": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 25}
    ],
    "Mahboula": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Maidan Hawally": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Mangaf": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Jahra", "price": 30}
    ],
    "Mansouriya": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 20}
    ],
    "Messila": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Mina Abd Allah": [
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Mubarak AlKabeer", "price": 15},
        {"to": "Kuwait", "price": 25},
        {"to": "Hawalli", "price": 25},
        {"to": "Farwaniyah", "price": 30},
        {"to": "Jahra", "price": 35}
    ],
    "Mirqab": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 25}
    ],
    "Mishref": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Mubarak Al Kabeer": [
        {"to": "Kuwait", "price": 12},
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Mubarak AlAbdullah (West Mishref)": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Naeem": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 20},
        {"to": "Kuwait", "price": 20},
        {"to": "Jahra", "price": 20},
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak AlKabeer", "price": 30}
    ],
    "Nahdha": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 20},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak AlKabeer", "price": 25}
    ],
    "Naseem": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 20},
        {"to": "Kuwait", "price": 20},
        {"to": "Jahra", "price": 20},
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak AlKabeer", "price": 30}
    ],
    "North West Al Sulaibikhat": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 20},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak AlKabeer", "price": 30}
    ],
    "Nuzha": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Old Jahra": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 20},
        {"to": "Hawalli", "price": 20},
        {"to": "Kuwait", "price": 20},
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak AlKabeer", "price": 30}
    ],
    "Om Alhaiman (Ali Sabah Al Salem)": [
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak AlKabeer", "price": 20},
        {"to": "Kuwait", "price": 25},
        {"to": "Hawalli", "price": 25},
        {"to": "Farwaniyah", "price": 30},
        {"to": "Jahra", "price": 35}
    ],
    "Omariya": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Oyoun": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 20},
        {"to": "Kuwait", "price": 20},
        {"to": "Jahra", "price": 20},
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak AlKabeer", "price": 30}
    ],
    "Qadsiya": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Qairawan": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Mubarak AlKabeer", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Qasr": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 20},
        {"to": "Kuwait", "price": 20},
        {"to": "Jahra", "price": 20},
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak AlKabeer", "price": 30}
    ],
    "Qibla": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20},
        {"to": "Chalet", "price": 30}
    ],
    "Qortuba": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Qurain": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Rabia": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 20}
    ],
    "Rawda": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Rehab": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Rigai": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Riqqa": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Kuwait", "price": 15},
        {"to": "Chalet", "price": 25},
        {"to": "Jahra", "price": 30}
    ],
    "Rumaithiya": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Saad Al Abdullah": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 20},
        {"to": "Mubarak AlKabeer", "price": 25},
        {"to": "Al Ahmadi", "price": 30}
    ],
    "Sabah Al Ahmad": [
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Mubarak AlKabeer", "price": 25},
        {"to": "Kuwait", "price": 30},
        {"to": "Hawalli", "price": 30},
        {"to": "Farwaniyah", "price": 35},
        {"to": "Jahra", "price": 40}
    ],
    "Sabah Al Nasser": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 20}
    ],
    "Sabah Al Salem": [
        {"to": "Kuwait", "price": 12},
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Sabahiyah": [
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Jahra", "price": 30}
    ],
    "Sabhan": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 30}
    ],
    "Salam": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Salhiyah": [
        {"to": "Hawalli", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Salmiya": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Salwa": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Farwaniyah", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Shaab": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Shaab Al Bahry": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Shamiya": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Sharq": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 25}
    ],
    "Sheikh Jaber AlAhmad AlSabah Bridge 1": [
        {"to": "Kuwait", "price": 20},
        {"to": "Mubarak AlKabeer", "price": 20},
        {"to": "Al Ahmadi", "price": 25},
        {"to": "Jahra", "price": 25},
        {"to": "Hawalli", "price": 30},
        {"to": "Farwaniyah", "price": 35}
    ],
    "Sheikh Jaber AlAhmad AlSabah Bridge 2": [
        {"to": "Farwaniyah", "price": 30},
        {"to": "Hawalli", "price": 30},
        {"to": "Kuwait", "price": 30},
        {"to": "Al Ahmadi", "price": 35},
        {"to": "Jahra", "price": 35},
        {"to": "Mubarak AlKabeer", "price": 35}
    ],
    "Sheikh Jaber AlAhmad AlSabah Bridge 3": [
        {"to": "Farwaniyah", "price": 30},
        {"to": "Hawalli", "price": 30},
        {"to": "Kuwait", "price": 30},
        {"to": "Al Ahmadi", "price": 40},
        {"to": "Jahra", "price": 40},
        {"to": "Mubarak AlKabeer", "price": 40}
    ],
    "Shuhada": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ],
    "Shuwaikh Administrative": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Shuwaikh Educational": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Shuwaikh Industrial": [
        {"to": "Kuwait", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Shuwaikh Medical": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Shuwaikh Port": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Shuwaikh Residential": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "South Abdullah AlMubarak": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Kuwait", "price": 15},
        {"to": "Jahra", "price": 15},
        {"to": "Mubarak AlKabeer", "price": 25},
        {"to": "Al Ahmadi", "price": 30}
    ],
    "South Sabahiya": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Hawalli", "price": 20},
        {"to": "Kuwait", "price": 20},
        {"to": "Farwaniyah", "price": 25},
        {"to": "Jahra", "price": 30}
    ],
    "Sulaibikhat": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20},
        {"to": "Mubarak AlKabeer", "price": 20}
    ],
    "Sulaibiya": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Mubarak AlKabeer", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 20}
    ],
    "Surra": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Al Ahmadi", "price": 20},
        {"to": "Jahra", "price": 25}
    ],
    "Taima": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 20},
        {"to": "Kuwait", "price": 20},
        {"to": "Jahra", "price": 20},
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak AlKabeer", "price": 30}
    ],
    "Waha": [
        {"to": "Farwaniyah", "price": 15},
        {"to": "Hawalli", "price": 20},
        {"to": "Kuwait", "price": 20},
        {"to": "Jahra", "price": 20},
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak AlKabeer", "price": 30}
    ],
    "West Abdullah Almubarak": [
        {"to": "Farwaniyah", "price": 12},
        {"to": "Kuwait", "price": 15},
        {"to": "Hawalli", "price": 15},
        {"to": "Jahra", "price": 20},
        {"to": "Al Ahmadi", "price": 30},
        {"to": "Mubarak AlKabeer", "price": 30}
    ],
    "West Abu Fatira Al Herafia": [
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Kuwait", "price": 12},
        {"to": "Al Ahmadi", "price": 12},
        {"to": "Farwaniyah", "price": 20},
        {"to": "Jahra", "price": 30}
    ],
    "Yarmouk": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 20}
    ],
    "Zahra": [
        {"to": "Kuwait", "price": 12},
        {"to": "Mubarak AlKabeer", "price": 12},
        {"to": "Farwaniyah", "price": 12},
        {"to": "Hawalli", "price": 12},
        {"to": "Al Ahmadi", "price": 15},
        {"to": "Jahra", "price": 25}
    ]
}
