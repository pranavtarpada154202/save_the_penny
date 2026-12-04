
def get_piggy_mood(percentage):
    if percentage < 50:
        return "Happy", "Great going!"
    elif percentage < 80:
        return "Okay", "Keep an eye on it."
    elif percentage <= 100:
        return "Worried", "Slow down!"
    else:
        return "Broke", "Piggy is empty!"


def get_badges(expenses, percentage):
    badges = []

    if len(expenses) >= 1:
        badges.append("First Step")

    if len(expenses) >= 10:
        badges.append("Record Keeper")

    if len(expenses) >= 10 and percentage < 80:
        badges.append("Smart Saver")

    return badges
