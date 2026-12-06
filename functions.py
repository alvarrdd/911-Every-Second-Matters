def choose(prompt, choices):
    print(prompt)
    for number in range(len(choices)):
        print(str(number + 1) + ". " + choices[number])
    answer = input("> ").strip()
    while answer not in [str(number + 1) for number in range(len(choices))]:
        print("Choose one of the displayed numbers.")
        answer = input("> ").strip()
    return int(answer)


def update_score(state, points, danger, delay, info, trust):
    state["points"] += points
    state["danger"] += danger
    state["delay"] += delay
    state["info"] += info
    state["trust"] += trust
    return state


def get_rank(points, mistakes, calls):
    if calls == 0:
        return "Rookie"
    elif points >= 100 and mistakes <= 1:
        return "Gold Dispatcher"
    elif points >= 40:
        return "Steady Operator"
    else:
        return "Trainee"


def show_history(history):
    if len(history) == 0:
        print("No completed calls this session.")
    else:
        for number in range(len(history)):
            item = history[number]
            print(str(number + 1) + ". " + item["call"] + " — " + str(item["points"]) + " points")
            print("   " + item["outcome"])
