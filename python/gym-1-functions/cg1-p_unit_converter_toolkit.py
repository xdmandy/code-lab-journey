# Unit converter toolkit  (Gym 1: Functions in two languages)
# Task cg1-p · project · solved 2026-12-16 · hints used: 3

def km_to_miles(km):
    return km*0.621371

def kg_to_lb(kg):
    return kg*2.20462

def hms(seconds):
    hour = seconds//3600
    mins = (seconds%3600)//60
    second = seconds%60
    return f"{hour}:{mins:02d}:{second:02d}"

def bmi(weight_kg, height_m):
    b = weight_kg/(height_m*height_m)
    return round(b, 1)
