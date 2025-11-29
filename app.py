import re
import random
from responses import TEMPLATES

def is_car_problem(text):
    problem_keywords = r'(nie działa|zepsuł|problem|awaria|uszkodz|dziwny dźwięk|nie odpala|grzeje|dymi|nie jedzie|lampka|błąd|check engine|nie hamuje|pali|traci moc)'
    return re.search(problem_keywords, text.lower())

def is_car_maintenance(text):
    maintenance_keywords = r'(przegląd|serwis|wymiana|konserwacja|olej|płyny|opony|hamulce|filtr|świece|przebieg|kilometr|dbanie)'
    return re.search(maintenance_keywords, text.lower())

def is_car_buying(text):
    buying_keywords = r'(kupno|kupię|sprzedam|kup|auto na sprzedaż|szukam auta|chcę kupić|polecasz|wybór|budżet|używane|nowe|dealer)'
    return re.search(buying_keywords, text.lower())

def is_car_performance(text):
    performance_keywords = r'(moc|osiągi|przyspieszenie|tuning|chiptuning|sportowy|wydech|turbo|silnik|km/h|prędkość|racing|wyścigi)'
    return re.search(performance_keywords, text.lower())

def is_question(text):
    return text.strip().endswith("?")

def is_unambiguous(text):
    return re.search(r'\b(tak|nie|chyba|raczej)\b', text.lower())

def is_emotional(text):
    return re.search(r'(wkurz|super|kocham|nienawidz|boję|strasz|wow)', text.lower())

def emotion_level(text):
    positive = len(re.findall(r"(super|ekscyt|wow|kocham)", text.lower()))
    negative = len(re.findall(r"(nienawidz|wkurz|boję|stres)", text.lower()))
    return "high" if positive > negative else "low"

def question_type(text):
    txt_lower = text.lower()
    if re.search(r"\b(ja|mi|mnie|dla mnie)\b", txt_lower):
        return "personal_question"
    if re.search(r"(ile|jaki|jaka|gdzie|kiedy|co to)", txt_lower):
        return "informational_question"
    if is_emotional(text):
        return "emotional_question"
    return "standard"

def choose_template(text):
    # Najpierw sprawdzamy kategorie tematyczne
    if is_car_problem(text):
        return random.choice(TEMPLATES["car_problems"])
    if is_car_maintenance(text):
        return random.choice(TEMPLATES["car_maintenance"])
    if is_car_buying(text):
        return random.choice(TEMPLATES["car_buying"])
    if is_car_performance(text):
        return random.choice(TEMPLATES["car_performance"])
    
    # Potem sprawdzamy typ pytania/wypowiedzi
    if is_question(text):
        q_type = question_type(text)
        return random.choice(TEMPLATES[q_type])
    if is_unambiguous(text):
        return random.choice(TEMPLATES["unambiguous_statement"])
    if is_emotional(text):
        level = emotion_level(text)
        if level == "high":
            return random.choice(TEMPLATES["high_emotion"])
        else:
            return random.choice(TEMPLATES["low_emotion"])
    return random.choice(TEMPLATES["neutral"])

def start_chatbot():
    print("Witaj! Jestem botem motoryzacyjnym. Napisz 'quit', aby zakończyć.")
    while True:
        user_input = input("\nTy: ")
        if user_input.lower() == "quit":
            print("Bot: Do zobaczenia! Szerokości!")
            break
        response = choose_template(user_input)
        print("Bot:", response)

if __name__ == "__main__":
    start_chatbot()