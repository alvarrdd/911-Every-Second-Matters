history = []
stats = {"points": 0, "completed": 0, "successes": 0, "mistakes": 0}


def load_history():
    saved_history = []
    try:
        history_file = open("call_history.txt", "r")
        saved_lines = history_file.readlines()
        history_file.close()
    except FileNotFoundError:
        return saved_history
    except OSError:
        print("Saved call history could not be opened. Starting with an empty history.")
        return saved_history

    for line in saved_lines:
        fields = line.strip().split("|")
        if len(fields) == 5:
            try:
                saved_history.append({
                    "call": fields[0],
                    "outcome": fields[1],
                    "points": int(fields[2]),
                    "success": fields[3] == "1",
                    "mistake": fields[4] == "1"
                })
            except ValueError:
                print("One damaged history entry was skipped.")
    return saved_history


def save_history(record):
    try:
        history_file = open("call_history.txt", "a")
        history_file.write(
            record["call"] + "|" + record["outcome"] + "|" + str(record["points"]) + "|" +
            str(int(record["success"])) + "|" + str(int(record["mistake"])) + "\n"
        )
        history_file.close()
    except OSError:
        print("Call finished, but its result could not be saved to call_history.txt.")


def rule(char="─", width=68):
    print(char * width)


def call_header(title, call_time):
    """Draw a small dispatch-console header with built-in print statements."""
    print("\n" + "═" * 68)
    print("911 DISPATCH  |  LIVE CALL                                  " + call_time)
    print("CALLER ON LINE  •  " + title.upper())
    print("═" * 68)


def pause(message):
    try:
        input(message)
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. The shift is closing safely.")
        raise SystemExit


def choose(prompt, choices, pause_before=True):
    if pause_before:
        pause("\n[Story update received] Press Enter to respond... ")
    rule()
    print("YOUR RESPONSE")
    print(prompt)
    rule()
    for number in range(len(choices)):
        print("  " + str(number + 1) + "   " + choices[number])
    answer = read_choice()
    while answer not in [str(number + 1) for number in range(len(choices))]:
        print("Enter a number from 1 to " + str(len(choices)) + ".")
        answer = read_choice()
    return int(answer)


def read_choice():
    try:
        return input("> ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. The shift is closing safely.")
        raise SystemExit


def consequence(text, points, state, danger=0, delay=0, info=0, trust=0, evidence=0):
    print("\n" + text)
    state["points"] += points
    state["danger"] += danger
    state["delay"] += delay
    state["info"] += info
    state["trust"] += trust
    state["evidence"] += evidence
    if state["danger"] >= 5:
        safety = "CRITICAL"
    elif state["danger"] >= 2:
        safety = "AT RISK"
    else:
        safety = "UNCERTAIN"
    if state["info"] >= 4:
        information = "STRONG"
    elif state["info"] >= 2:
        information = "PARTIAL"
    else:
        information = "LIMITED"
    print("\nINCIDENT STATUS")
    print("  Caller safety       " + safety)
    print("  Response delay      " + str(state["delay"]) + " min")
    print("  Information gathered " + information)
    print("  Caller trust        " + str(state["trust"]))
    rule("·")


def resolve(title, ending, state, success, mistake=False, bonus=0):
    state["points"] += bonus
    stats["completed"] += 1
    stats["points"] += state["points"]
    if success:
        stats["successes"] += 1
    if mistake:
        stats["mistakes"] += 1
    record = {
        "call": title,
        "outcome": ending,
        "points": state["points"],
        "success": success,
        "mistake": mistake
    }
    history.append(record)
    save_history(record)
    print("\n" + "═" * 68)
    print("CALL ENDED  |  " + ending)
    print("Scenario score: " + str(state["points"]) + " (bonus " + str(bonus) + ")")
    print("Caller safety: " + ("critical" if state["danger"] >= 5 else "at risk" if state["danger"] >= 2 else "uncertain"))
    print("═" * 68)
    pause("Press Enter to return to the shift... ")


def silent_emergency():
    title = "Silent Emergency"
    state = {"points": 0, "danger": 0, "delay": 0, "info": 0, "trust": 0, "evidence": 0}
    call_header(title, "02:14 AM")
    print("INCOMING CALL — 02:14 — Maple Court Apartments. Three floors, 24 units, unit unknown.")
    print('Dispatcher: “911. What is your emergency?” Nothing. Then fast, close breathing. Three soft knocks.')
    choice = choose("The knocks might be a signal or the phone against a wall. What do you do?", ["Whisper calmly: ‘If you need help, knock once for yes.’", "Mute your mic, keep listening, and dispatch to the phone location now.", "Keep asking in a normal voice what is happening."])
    if choice == 1:
        print("One knock. ‘Is someone with you?’ One knock.")
        consequence("A quiet signal builds trust and gives you a little information.", 6, state, danger=1, info=2, trust=1)
    elif choice == 2:
        consequence("Units leave a minute sooner. You learn nothing yet, but the phone location is being checked.", 6, state)
    else:
        consequence("Your voice carries from the phone. A floorboard creaks.", -6, state, danger=2, trust=-1)
    print("\nCALL UPDATE: A calm man's voice asks, ‘Who are you talking to?’ The breathing stops. A mattress creaks. Officers are 90 seconds out; floor and unit unknown. She is hiding under a bed.")
    choice = choose("Officers need a door and a unit number.", ["Whisper: ‘Tap out your floor, then your unit number.’", "Stay silent; contact the manager and check prior calls.", "Whisper that police are coming so he stops."])
    if choice == 1 and state["danger"] <= 1:
        consequence("She taps ‘2…1…4’. Officers have Unit 214.", 8, state, info=3, trust=1)
    elif choice == 1:
        consequence("He hears the tapping. The caller goes still.", -6, state, danger=2)
    elif choice == 2:
        consequence("Unit 214 is confirmed, but about 70 seconds are lost.", 6, state, delay=1, info=2)
    else:
        consequence("The man asks who she told. The warning provokes him.", -10, state, danger=3, trust=-2)
    print("\nCALL UPDATE: He picks up the phone, pleasant and relaxed: ‘Sorry, my girlfriend’s phone keeps dialing by itself. Everything’s fine. Cancel anyone you sent.’ Officers are 40 seconds out.")
    choice = choose("He sounds completely credible.", ["Keep the line open and let units continue.", "Ask him to put her on the phone.", "Accept his explanation and cancel units."])
    if choice == 1:
        consequence("He sets the phone down. The line stays live and officers keep coming.", 10, state, trust=1)
    elif choice == 2:
        consequence("‘She’s asleep.’ A long pause. Footsteps move toward the bed.", 2, state, danger=1)
    else:
        consequence("The line goes quiet. Officers turn around in the stairwell.", -15, state, danger=3, delay=2)
    print("\nFINAL UPDATE: A knock at the apartment door. The man greets officers in the same pleasant voice.")
    choice = choose("What do you relay?", ["Tell officers the phone is in the bedroom, line open, caller may be hidden; suspect is calm and denying.", "Ask officers to wait outside for backup because he sounds calm.", "Tell the caller to call out to officers."])
    if choice == 1:
        consequence("Officers separate him from the bedroom and find her under the bed.", 10, state, info=1)
    elif choice == 2:
        consequence("Two minutes pass with her alone in the bedroom.", 3, state, danger=1, delay=2)
    else:
        consequence("Her voice reaches the man first.", -8, state, danger=2)
    if state["danger"] <= 1:
        resolve(title, "Heard in Time — she is found alive with minor injuries; the suspect is arrested.", state, True, bonus=25)
    elif state["danger"] <= 4:
        resolve(title, "Too Many Seconds — she is badly hurt but alive.", state, True, True, bonus=20)
    else:
        resolve(title, "The Quiet Line — units arrive late or leave; she is critically injured and he is gone.", state, False, True)


def balcony():
    title = "Trapped on the Balcony"
    state = {"points": 0, "danger": 0, "delay": 0, "info": 0, "trust": 0, "evidence": 0}
    call_header(title, "05:40 PM")
    print("INCOMING CALL — 17:40 — heavy rain. 12 Linden Street, Apt 3B. Units ETA five minutes.")
    print("Daniel, age 10, whispers: ‘There are men in my house. I’m on the balcony.’ Drawers and glass break inside.")
    print("Mrs. Anna calls softly from the neighboring balcony: ‘Daniel? Come to my apartment!’ The balconies have a wet railing and a gap.")
    choice = choose("Daniel asks whether to go to Mrs. Anna.", ["Tell him to climb to her balcony now.", "Tell him to move away from the railing, stay quiet and hidden.", "Tell him to go inside and lock a room."])
    rail = False
    if choice == 1:
        rail = True
        consequence("Daniel climbs onto the wet rail. The door handle rattles; he freezes outside.", -8, state, danger=1)
    elif choice == 2:
        consequence("He crouches behind a planter. The handle rattles once and stops.", 8, state)
    else:
        consequence("He opens the door beside a burglar. Daniel is shoved down, bruised; the men run.", -8, state, danger=3)
    if rail:
        print("\nUPDATE: ‘My hands are slipping.’ Mrs. Anna has his sleeve. The door handle turns. Units are three minutes out.")
        choice = choose("Daniel is outside the railing.", ["Tell Mrs. Anna to pull him across now.", "Tell Daniel to climb back over his side and crouch.", "Tell Daniel to hold still until officers arrive."])
        if choice == 1:
            consequence("Both fall onto her balcony, scraped but safe.", 2, state, danger=1)
        elif choice == 2:
            consequence("His foot slips, but he gets over. The door opens behind him.", 3, state, danger=2)
        else:
            consequence("After 40 seconds his wet grip gives out. The fall is fatal.", -15, state, danger=5)
            resolve(title, "The Wet Rail — the fall follows from the rain, the exposed rail, and the instruction to hold on.", state, False, True)
            return
    else:
        print("\nUPDATE: Mrs. Anna has a spare key but thinks one burglar saw her.")
        choice = choose("How do you use the neighbor's help?", ["Ask Mrs. Anna to enter with her key.", "Ask her to stay in her locked apartment and keep talking to Daniel.", "Ask her to go downstairs and find help."])
        if choice == 1:
            consequence("A burglar meets her in the hallway and shoves her into the wall; her wrist may be broken.", -4, state, danger=2)
        elif choice == 2:
            consequence("Her calm voice keeps Daniel hidden and still.", 10, state, trust=1)
        else:
            consequence("She leaves the balcony; Daniel is alone and she is pushed aside in the stairwell.", 2, state, danger=1, delay=1)
    print("\nUPDATE: A gentle tap on the glass. A warm male voice says, ‘Daniel? Your dad sent me.’ Mrs. Anna whispers: ‘I know that voice. He lives in our building.’ Units two minutes out.")
    choice = choose("The man knows Daniel's name.", ["Tell Daniel not to answer or open; keep the phone silent.", "Ask Daniel to whisper his dad's name.", "Ask Mrs. Anna to shout a warning."])
    if choice == 1:
        consequence("The man waits, then moves away.", 10, state, trust=1)
    elif choice == 2:
        consequence("The man guesses ‘Frank’ and now knows Daniel is just behind the door.", -4, state, danger=2)
    else:
        consequence("Mrs. Anna reveals herself. ‘Anna? Mind your business,’ the man says.", 2, state, danger=1)
    print("\nFINAL UPDATE: The men are leaving. One stops outside and looks up at the balconies. Police are two minutes out.")
    choice = choose("What is safest?", ["Keep Daniel hidden and quiet; ask Mrs. Anna to describe the man from her window.", "Tell Daniel to wave to police when they arrive.", "Send Mrs. Anna outside to warn police."])
    if choice == 1:
        consequence("The description gives officers a name and a door.", 10, state, info=2)
    elif choice == 2:
        consequence("Daniel stands in the rain and the man sees him.", 2, state, danger=2)
    else:
        consequence("Mrs. Anna meets the man at the front door.", -5, state, danger=2)
    if state["danger"] <= 2:
        resolve(title, "Quiet Until They Came — Daniel and Mrs. Anna are safe; the neighbor is identified.", state, True, bonus=40)
    elif state["danger"] <= 5:
        resolve(title, "He Knew My Name — Daniel is safe but shaken; Mrs. Anna is injured and the men escape for now.", state, True, True, bonus=30)
    else:
        resolve(title, "A dangerous chain of choices leaves both residents at risk as police arrive.", state, False, True)


def confession():
    title = "The Confession"
    state = {"points": 0, "danger": 0, "delay": 0, "info": 0, "trust": 0, "evidence": 0}
    call_header(title, "01:36 AM")
    print("INCOMING CALL — 01:36 — prepaid mobile, no location data. Caller: ‘Tell a girl's parents I'm sorry. Her name was Emily. She isn't coming home.’")
    print("He says he killed Emily, hid her, and wants to end his life. Wind moves through a broken space; water drips; metal shifts against concrete.")
    choice = choose("How do you begin?", ["Ask directly whether he plans to kill himself tonight and whether he has something with him.", "Acknowledge his pain and let him talk before harder questions.", "Promise his message will reach her parents if he gives Emily's location."])
    if choice == 1:
        consequence("He confirms he is in danger but becomes guarded.", 8, state, trust=-1, info=1)
    elif choice == 2:
        consequence("He talks more and mentions helping Emily's family search. Two minutes pass.", 6, state, delay=1, trust=2)
    else:
        consequence("He realizes you are trading. You cannot promise secrecy, and trust drops.", -8, state, trust=-2)
    print("\nUPDATE: He names Emily's parents, Michael and Sarah Carter. Her mother once hugged him and thanked him for helping search. He still has a birthday photo of Emily.")
    choice = choose("What do you ask next?", ["Ask him to describe the last place they were together.", "Tell him her parents deserve the truth; ask him to stay on the line while help is arranged.", "Be honest that officers must come to keep him safe."])
    if choice == 1:
        consequence("He describes a quiet place where they used to meet.", 3, state, info=1)
    elif choice == 2:
        consequence("He is wary of the word ‘help’ but stays on the line.", 6, state, trust=1)
    else:
        consequence("He says ‘I told you no police,’ but the line stays open and you gain a location clue.", 5, state, trust=-1, info=1)
    print("\nUPDATE: He is near the old railway station, in a building where they met. Carrier ping: within 500 m. ‘She's here. She's been here the whole time. Will her parents ever forgive me?’")
    choice = choose("How do you answer?", ["You cannot speak for them; the truth gives them a chance at peace.", "Keep focus on him and ask what is around him.", "Be honest that grief will take time, but he can stay alive and tell them."])
    if choice == 1:
        consequence("He listens, shaking.", 5, state, trust=1)
    elif choice == 2:
        consequence("He describes a broken stairwell window facing the tracks.", 6, state, info=2)
    else:
        consequence("Your honest answer is heavy; a very long pause follows.", -3, state, trust=-1, danger=1)
    print("\nFINAL UPDATE: Emily's phone lights up with her mother's call. Units are staged within 500 m, not yet on scene.")
    choice = choose("What do you do?", ["Keep him with you, ask him to move away from anything dangerous, describe his surroundings.", "Tell him police are outside even though that is not confirmed.", "End the call and let officers search the radius."])
    if choice == 1:
        consequence("He steps away from the metal object and describes the stairwell; units are directed to him.", 12, state, info=2, trust=1)
        resolve(title, "The Confession Is Complete — police reach him alive; investigators find Emily.", state, True, bonus=50)
    elif choice == 2:
        consequence("He listens at the door, hears nothing, and says ‘You lied.’ The line goes dead.", -12, state, trust=-3, danger=2)
        if state["trust"] < -3:
            resolve(title, "The Last Call — after being deceived, he ends the call; his fate is unknown.", state, False, True)
        else:
            resolve(title, "The Connection Is Lost — officers continue searching without an exact location.", state, False, True)
    else:
        consequence("The phone keeps buzzing as the call ends; officers have only the search radius.", -10, state, delay=2)
        resolve(title, "The Connection Is Lost — the exact location is not found in time.", state, False, True)


def party_call():
    title = "The Party Call"
    state = {"points": 0, "danger": 0, "delay": 0, "info": 0, "trust": 0, "evidence": 0}
    call_header(title, "12:42 AM")
    print("INCOMING CALL — 00:42 Saturday — anonymous, Orchard Lane area; two units free and one priority call pending.")
    print("Caller panics: ‘Something terrible is happening at a party! I did something stupid. They mocked me. I wanted to show them. Help my friends.’ A car door shuts; call drops.")
    choice = choose("How do you respond to the disconnected call?", ["Treat it as serious; send both units and make one calm callback.", "Wait until one unit frees up for a welfare check.", "Call repeatedly and demand his name before sending anyone."])
    if choice == 1:
        consequence("Units arrive in six minutes. Callback rings out.", 8, state, info=1)
    elif choice == 2:
        consequence("The unit arrives eight minutes late.", -8, state, delay=8)
    else:
        consequence("He does not answer; then his phone goes off.", -2, state, delay=4, trust=-2)
    print("\nRADIO UPDATE: Fifteen juveniles at the party, several drinking. Everyone says nothing happened. Lights flicker; one girl cries. Guest list was sixteen.")
    choice = choose("What are your priorities?", ["Check for anyone hurt or in danger inside and outside; stage EMS.", "Get names and a headcount; hold everyone there.", "Separate teens and investigate who made the call."])
    if choice == 1:
        consequence("A sweep finds blood in the backyard early.", 8, state, info=2)
    elif choice == 2:
        consequence("The girl names Mark in two minutes, but no one checks the yard yet.", 6, state, delay=3, info=2)
    else:
        consequence("The teens close ranks. Ten minutes pass.", 1, state, delay=6)
    print("\nUPDATE: Teens say Mark was mocked and left angry. He was not alone. Mark and Jake argued outside; something broke. Officers find blood in the backyard. Jake, 17, is also missing.")
    choice = choose("What do you tell officers?", ["Secure the scene, request EMS, search for both teens, broadcast descriptions.", "Identify the anonymous caller before anything else.", "Release intoxicated teens to parents to free officers."])
    if choice == 1:
        consequence("EMS is staged and the search begins.", 10, state, info=1)
    elif choice == 2:
        consequence("Eight minutes go to the caller. Jake's condition worsens.", -4, state, delay=6)
    else:
        consequence("A witness leaves with a parent and cannot be found again.", 2, state, delay=2, info=-1)
    print("\nSECOND CALL — 01:26. Caller says he is near a gas station. ‘Jake wasn't supposed to get hurt.’ Phone ping moves between Eastside Fuel and North Road Gas.")
    choice = choose("Final dispatch decision?", ["Send one unit to each station, stage EMS, request an emergency location ping.", "Send everything to Eastside Fuel, the closer one.", "Hold units until ping returns so sirens do not startle him."])
    if choice == 1:
        consequence("Mark is found within four minutes. Jake is in the car, conscious and bleeding.", 12, state, info=2)
    elif choice == 2:
        consequence("Mark is at the other station; found nine minutes later.", 2, state, delay=5)
    else:
        consequence("The ping arrives after 50 seconds, but Mark's phone is already off.", 4, state, delay=2)
    if state["delay"] <= 5 and choice == 1:
        resolve(title, "Everyone Is Found — Jake receives medical help; Mark cooperates.", state, True, bonus=40)
    elif state["delay"] <= 12:
        resolve(title, "One Friend Is Still Missing — Mark is found, but Jake's location remains unknown.", state, True, True, bonus=10)
    else:
        resolve(title, "The Lost Opportunity — help came late and Jake's condition worsens.", state, False, True)


def crying_house():
    title = "The Crying House"
    state = {"points": 0, "danger": 0, "delay": 0, "info": 0, "trust": 0, "evidence": 0}
    call_header(title, "11:48 PM")
    print("INCOMING CALL — 23:48 — 43 Cedar Lane, a vacant house. Mrs. Margarita entered after seeing an upstairs light and hearing a child cry.")
    print("She found toys but no child. The crying stopped, then started again. Units ETA six minutes.")
    choice = choose("A child may be hurt, and she is alone inside.", ["Tell her to leave now and wait outside in the light.", "Ask her to follow the sound and report its location without touching anything.", "Tell her to search the room and closet carefully."])
    if choice == 1:
        consequence("She moves toward the stairs. A floorboard creaks below.", 10, state, info=1)
    elif choice == 2:
        consequence("The crying stops when she freezes, starts when she moves. She finds something under the bed.", 2, state, danger=1, info=1)
    else:
        consequence("She searches frantically, shaking, and disturbs the room.", -6, state, danger=2, info=1)
    print("\nUPDATE: A small necklace with a pendant is under the bed. The crying comes from it, then changes to a woman's recorded voice: ‘Please… somebody help me…’ A floorboard creaks downstairs.")
    choice = choose("Someone may be inside. What should she do with the pendant?", ["Pick it up and bring it outside.", "Leave it untouched and get ready to leave.", "Stay beside it and listen for more."])
    if choice == 1:
        consequence("Her fingerprints are on it; the recording may restart.", -4, state, danger=1, evidence=-1)
    elif choice == 2:
        consequence("She steps away. The item remains for police to examine.", 8, state, evidence=1)
    else:
        consequence("Footsteps approach; by the time police arrive, the necklace is gone.", -8, state, danger=2, evidence=-2)
    print("\nUPDATE: Slow footsteps climb the stairs and stop at the landing. She cannot see who it is. The front door is at the bottom of the main stairs; units are two minutes away.")
    choice = choose("How can she stay safest?", ["Lock herself in the child's room, stay low, keep the line open.", "Go quickly down the main stairs to the front door.", "Hide in the closet and stay silent."])
    if choice == 1:
        consequence("Footsteps stop outside. Sirens sound; the intruder retreats through a back door.", 10, state)
    elif choice == 2:
        consequence("She escapes, but a person sees her face from the kitchen.", 4, state, danger=2, info=1)
    else:
        consequence("The closet handle turns, then stops as sirens arrive.", 4, state, danger=1)
    print("\nUPDATE: Police find staged toys; the family had no child. Missing woman Lena vanished three months ago. The pendant hides a recorder containing many voices, if it remains in the house. Mrs. Margarita recognizes the voice from missing-person posters. A man nearby wore the same pendant.")
    choice = choose("What should officers do with the description?", ["Broadcast her description now: tall, dark jacket, pendant on cord.", "Take a full statement first, then broadcast a better description.", "Ask Mrs. Margarita to walk the street with an officer to look for him."])
    if choice == 1:
        consequence("A unit finds a matching man within minutes.", 8, state, info=3)
    elif choice == 2:
        consequence("The description improves, but ten minutes pass and the man is gone.", 4, state, delay=10)
    else:
        consequence("An elderly caller is put outside at night near the person she fears.", -6, state, danger=2)
    if state["danger"] >= 4:
        resolve(title, "The Open Door — Mrs. Margarita is confronted and injured; the man escapes.", state, False, True)
    elif state["evidence"] < 0 or state["delay"] >= 10:
        resolve(title, "The Sound Without a Source — she is safe, but evidence is lost or the lead arrives late.", state, True, bonus=25)
    else:
        resolve(title, "He Was Wearing It — she is safe, the recording device is recovered, and a suspect is located.", state, True, bonus=40)


def show_history():
    print("\n=== PREVIOUS RESULTS ===")
    if len(history) == 0:
        print("No completed calls this session.")
    else:
        for number in range(len(history)):
            print(str(number + 1) + ". " + history[number]["call"] + " — " + str(history[number]["points"]) + " points")
            print("   " + history[number]["outcome"])
    pause("Press Enter to return...")


def show_statistics():
    print("\n=== OPERATOR STATISTICS ===")
    print("Calls completed: " + str(stats["completed"]))
    print("Successful responses: " + str(stats["successes"]))
    print("Critical mistakes: " + str(stats["mistakes"]))
    print("Total points: " + str(stats["points"]))
    if stats["completed"] == 0:
        rank = "Rookie"
    elif stats["points"] >= 100 and stats["mistakes"] <= 1:
        rank = "Gold Dispatcher"
    elif stats["points"] >= 40:
        rank = "Steady Operator"
    else:
        rank = "Trainee"
    print("Rank: " + rank)
    pause("Press Enter to return...")


def instructions():
    print("\nSHIFT GUIDE")
    print("Each call arrives as a short story update. Press Enter to reveal its response choices.")
    print("Choose 1, 2, or 3. Caller safety, response delay, information, and trust change as you act.")
    print("Your score appears when the call ends. Your decisions shape the ending.")
    print("The game is a Python console program. The supplied photographs remain in assets/images but are not drawn in the terminal.")
    print("Fictional training-style scenarios only; this game is not emergency dispatcher training.")
    pause("Press Enter to return...")


def start_shift():
    while True:
        print("\nSELECT A CALL")
        call = choose("Choose a call to answer.", ["Silent Emergency", "Trapped on the Balcony", "The Confession", "The Party Call", "The Crying House", "Return to main menu"], False)
        if call == 1:
            silent_emergency()
        elif call == 2:
            balcony()
        elif call == 3:
            confession()
        elif call == 4:
            party_call()
        elif call == 5:
            crying_house()
        else:
            return


def main():
    running = True
    while running:
        print("\n" + "═" * 48)
        print("                       911")
        print("              EVERY SECOND MATTERS")
        print("          EMERGENCY DISPATCH CONSOLE")
        print("═" * 48)
        choice = choose("MAIN MENU", ["Start New Shift", "View Call History", "View Operator Statistics", "Instructions", "Exit"], False)
        if choice == 1:
            start_shift()
        elif choice == 2:
            show_history()
        elif choice == 3:
            show_statistics()
        elif choice == 4:
            instructions()
        else:
            print("Shift ended. Thank you for answering the call.")
            running = False


history = load_history()
for saved_result in history:
    stats["completed"] += 1
    stats["points"] += saved_result["points"]
    if saved_result["success"]:
        stats["successes"] += 1
    if saved_result["mistake"]:
        stats["mistakes"] += 1

main()
