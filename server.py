"""No-JavaScript browser interface for 911: Every Second Matters.

Run with python3 server.py, then open http://localhost:8000.
This uses Python's standard library HTTP server and ordinary HTML forms.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
from html import escape


LEVELS = [
    {
        "title": "Silent Emergency", "image": "assets/images/scenario1/hiding_under_bed.jpg", "time": "02:14 AM",
        "beats": [
            {"speaker": "INCOMING CALL · MAPLE COURT", "story": "SYSTEM UPDATE · 02:14. Mobile call. Maple Court Apartments: three floors, 24 units. Unit unknown.\n\nDISPATCHER: ‘911. What is your emergency?’\n\nNothing. Then breathing, fast and very close. Three soft knocks. Then silence. The line has been open for 30 seconds.", "question": "The knocks might be a signal, or the phone against a wall. How do you respond?", "choices": [
                ("Whisper calmly: ‘If you need help, knock once for yes.’", "One knock. Asked if someone is there with her, she taps once again.", 6, 1, 0, 2, 1),
                ("Mute your mic, keep listening, and dispatch to the phone location now.", "Units leave sooner. You learn little, but a response is moving.", 6, 0, 0, 0, 0),
                ("Keep asking in a normal voice what is happening.", "Your voice carries from the phone. A floorboard creaks.", -6, 2, 0, 0, -1)]},
            {"speaker": "RADIO · OFFICERS APPROACHING", "story": "A man asks, ‘Who are you talking to?’ The breathing stops. A mattress creaks above the muffled phone.\n\nSYSTEM UPDATE · Officers are 90 seconds out. Floor and unit are unknown. The caller may be hiding under a bed.", "question": "Officers need the unit number. What do you ask?", "choices": [
                ("Whisper: ‘Tap out your floor, then your unit number.’", "She taps ‘2…1…4’. Officers have Unit 214.", 8, 0, 0, 3, 1),
                ("Stay silent; contact the manager and check prior calls.", "Unit 214 is confirmed, but time is lost.", 6, 0, 1, 2, 0),
                ("Whisper that police are coming so he stops.", "‘Police? Who did you tell?’ The warning provokes him.", -10, 3, 0, 0, -2)]},
            {"speaker": "CALLER · MALE VOICE, CALM", "story": "The phone is picked up. A pleasant, relaxed voice says: ‘Sorry. My girlfriend’s phone keeps dialing by itself. Everything’s fine. Cancel anyone you sent.’\n\nSYSTEM UPDATE · Officers are 40 seconds out. He sounds completely credible.", "question": "Do you keep units coming?", "choices": [
                ("Keep the line open and let units continue.", "He sets the phone down. Officers keep coming.", 10, 0, 0, 0, 1),
                ("Ask him to put her on the phone.", "‘She’s asleep.’ Footsteps move toward the bed.", 2, 1, 0, 0, 0),
                ("Accept his explanation and cancel units.", "The line goes quiet. Officers turn around in the stairwell.", -15, 3, 2, 0, -2)]},
            {"speaker": "SYSTEM · OFFICERS REQUESTING INFORMATION", "story": "A knock at the apartment door. The man greets officers in the same pleasant voice. Your line is still open. Officers need to know what may be behind the bedroom door.", "question": "What do you relay?", "choices": [
                ("Relay that the phone is in the bedroom, the caller may be hidden, and the suspect is calm and denying.", "Officers separate him from the bedroom and find her under the bed.", 10, 0, 0, 1, 1),
                ("Ask officers to wait outside for backup because he sounds calm.", "Two minutes pass with her alone in the bedroom.", 3, 1, 2, 0, 0),
                ("Tell the caller to call out to officers.", "Her voice reaches the man first.", -8, 2, 0, 0, -1)]}
        ]
    },
    {
        "title": "Trapped on the Balcony", "image": "assets/images/scenario2/daniel_balcony.jpg", "time": "05:40 PM",
        "beats": [
            {"speaker": "INCOMING CALL · 12 LINDEN STREET", "story": "SYSTEM UPDATE · 17:40. Dusk, heavy rain. 12 Linden Street, Apt 3B, third floor. Units ETA five minutes.\n\nDANIEL, whispering: ‘There are men in my house. I’m ten. I’m on the balcony.’ Drawers and glass break inside.", "question": "Daniel asks whether to go to Mrs. Anna’s neighboring balcony. What do you tell him?", "choices": [
                ("Tell him to climb to her balcony now.", "Daniel climbs onto the wet rail. The door handle rattles; he freezes outside.", -8, 2, 0, 1, 0),
                ("Tell him to move away from the railing, hide, and stay quiet.", "He crouches behind a planter. The handle rattles once and stops.", 8, 0, 0, 1, 1),
                ("Tell him to go inside and lock himself in a room.", "He opens the door beside a burglar. Daniel is shoved down; the men run.", -8, 3, 0, 1, -1)]},
            {"speaker": "CALLER · MRS. ANNA", "story": "MRS. ANNA, whispering from next door: ‘Daniel? Are you okay? Come to my apartment!’ The balconies are side by side, with a gap and a wet railing. A shadow moves behind the glass door. Units are three minutes away.", "question": "How do you use the neighbor’s help?", "choices": [
                ("Ask Mrs. Anna to enter with her key.", "A burglar meets her in the hallway and shoves her into the wall.", -4, 2, 0, 1, -1),
                ("Ask her to stay in her locked apartment and keep talking to Daniel.", "Her calm voice keeps Daniel still and hidden.", 10, 0, 0, 1, 1),
                ("Ask her to go downstairs and find help.", "She leaves the balcony. Daniel is alone, and she is pushed aside in the stairwell.", 2, 1, 1, 0, -1)]},
            {"speaker": "CALLER · MRS. ANNA, BARELY A BREATH", "story": "A gentle tap on the glass. A warm male voice says: ‘Daniel? Your dad sent me to get you.’\n\nMRS. ANNA: ‘I know that voice. He lives in our building.’ Units are two minutes out. The man knows Daniel’s name.", "question": "What do you tell Daniel?", "choices": [
                ("Tell Daniel not to answer or open; keep the phone silent.", "The man waits, then moves away.", 10, 0, 0, 1, 1),
                ("Ask Daniel to whisper his dad’s name.", "The man guesses ‘Frank’ and knows Daniel is just behind the door.", -4, 2, 0, 0, -1),
                ("Ask Mrs. Anna to shout a warning.", "Mrs. Anna reveals herself. The man tells her to mind her business.", 2, 1, 0, 0, -1)]},
            {"speaker": "RADIO · OFFICERS INBOUND", "story": "DANIEL: ‘They’re leaving. One of them stopped outside. He’s looking up.’ Mrs. Anna sees him watching the balconies. Police are two minutes away.", "question": "What should happen now?", "choices": [
                ("Keep Daniel hidden and quiet; have Mrs. Anna describe the man from her window.", "The description gives officers a name and a door.", 10, 0, 0, 2, 1),
                ("Tell Daniel to wave to police when they arrive.", "Daniel stands in the rain and the man sees him.", 2, 2, 0, 0, 0),
                ("Send Mrs. Anna outside to warn police.", "Mrs. Anna meets the man at the front door.", -5, 2, 0, 0, -1)]}
        ]
    },
    {
        "title": "The Confession", "image": "assets/images/scenario3/confession_window.jpg", "time": "01:36 AM",
        "beats": [
            {"speaker": "INCOMING CALL · NO LOCATION DATA", "story": "SYSTEM UPDATE · 01:36. Prepaid mobile. No location data.\n\nCALLER: ‘Tell a girl’s parents that I’m sorry. Her name was Emily.’ He says they argued, he lost control, killed her, and hid her. Everyone thinks she is missing.\n\nHe starts to cry. ‘I want to end my life.’ Wind through a broken space. Water dripping.", "question": "How do you begin?", "choices": [
                ("Ask directly if he plans to kill himself tonight and if he has something with him.", "He confirms immediate danger but grows guarded.", 8, 0, 0, 1, -1),
                ("Acknowledge his pain and let him talk before harder questions.", "He talks more and mentions helping the family search. Time passes.", 6, 0, 1, 0, 2),
                ("Promise his message will reach her parents if he gives her location.", "He realizes you are trading. You cannot promise secrecy; trust drops.", -8, 0, 0, 0, -2)]},
            {"speaker": "BACKGROUND · RAGGED BREATHING", "story": "Something metal shifts against concrete. He says he does not want police, only someone to listen. A supervisor is notified and a carrier location request begins.\n\nHe names Emily’s parents, Michael and Sarah Carter. He still has a photo from her birthday.", "question": "How do you build trust and gather useful information?", "choices": [
                ("Ask him to describe the last place he and Emily were together.", "He describes a quiet place they used to meet.", 3, 0, 0, 1, 0),
                ("Tell him her parents deserve the truth; ask him to stay while help is arranged.", "He is wary of the word ‘help,’ but stays on the line.", 6, 0, 0, 0, 1),
                ("Be honest that officers must come to keep him safe.", "He objects, but the line stays open and you gain a location clue.", 5, 0, 0, 1, -1)]},
            {"speaker": "BACKGROUND · A SLOW, STEADY DRIP", "story": "He is near the old railway station, in a building where they used to meet. A carrier ping places him within 500 meters.\n\nCALLER: ‘She’s here. She’s been here the whole time. Will her parents ever forgive me?’", "question": "What do you say?", "choices": [
                ("You cannot speak for them. The truth gives them a chance at peace.", "He listens, shaking.", 5, 0, 0, 0, 1),
                ("Keep focus on him and ask what is around him.", "He describes a broken stairwell window facing the tracks.", 6, 0, 0, 2, 0),
                ("Tell him grief will take time, but he can stay alive and tell them.", "Your honest answer is heavy. A long pause follows.", -3, 1, 0, 0, -1)]},
            {"speaker": "CALLER · ‘WILL YOU STAY WITH ME?’", "story": "A faint buzz. Emily’s phone is lighting up; it is her mother calling.\n\nSYSTEM UPDATE · Units are staged within 500 meters, not yet on scene. The caller is still on the line.", "question": "How do you keep him safe and help responders find him?", "choices": [
                ("Keep him with you, ask him to move away from danger, and describe the room.", "He steps away from the metal object and describes the stairwell. Units are directed to him.", 12, 0, 0, 2, 1),
                ("Tell him police are already outside, though that is not confirmed.", "He listens at the door. ‘You lied.’ The line goes dead.", -12, 2, 0, 0, -3),
                ("End the call and let officers search the radius.", "The phone keeps buzzing as the call ends. Exact location is unknown.", -10, 0, 2, 0, -2)]}
        ]
    },
    {
        "title": "The Party Call", "image": "assets/images/scenario4/party_response.jpg", "time": "12:42 AM",
        "beats": [
            {"speaker": "INCOMING CALL · ORCHARD LANE", "story": "SYSTEM UPDATE · 00:42, Saturday. Unknown number. Orchard Lane. Two units free, one priority call pending.\n\nCALLER: ‘Something terrible is happening at a party! I did something stupid. They kept making fun of me. Send help for my friends.’ A car door closes. Then dead air. Callback captured.", "question": "How do you respond to the disconnected call?", "choices": [
                ("Treat it as serious: send both units and make one calm callback.", "Units arrive in six minutes. The callback rings out.", 8, 0, 0, 1, 0),
                ("Wait until a unit frees up for a welfare check.", "The unit arrives late.", -8, 0, 8, 0, 0),
                ("Call repeatedly and demand his name before sending anyone.", "He does not answer, then his phone goes off.", -2, 0, 4, 0, -2)]},
            {"speaker": "RADIO · OFFICER ON SCENE", "story": "Fifteen juveniles are at the party, several drinking. Everyone says nothing happened. The lights flicker and the music is still playing. One girl is crying. The guest list says sixteen.", "question": "What are your priorities?", "choices": [
                ("Check for injured people inside and outside; stage EMS.", "A sweep finds blood in the backyard early.", 8, 0, 0, 2, 0),
                ("Get names and a headcount; hold everyone there.", "The girl names Mark, but nobody has checked the yard yet.", 6, 0, 3, 2, 0),
                ("Separate teens to find out who made the call.", "The teens close ranks. Time passes.", 1, 0, 6, 0, -1)]},
            {"speaker": "RADIO · MEDICAL RESPONSE REQUESTED", "story": "A teen says Mark was mocked and left angry. He was not alone. Mark and Jake argued outside; something broke. Officers find blood in the backyard. Jake is 17 and also missing.", "question": "What do you tell officers?", "choices": [
                ("Secure the scene, request EMS, search for both teens, broadcast descriptions.", "EMS is staged and the search begins.", 10, 0, 0, 1, 1),
                ("Identify the anonymous caller before anything else.", "Time goes to the caller. Jake’s condition worsens.", -4, 0, 6, 0, -1),
                ("Release intoxicated teens to parents to free officers.", "A witness leaves with a parent and cannot be found again.", 2, 0, 2, -1, -1)]},
            {"speaker": "SYSTEM · TWO POSSIBLE LOCATIONS", "story": "SYSTEM UPDATE · 01:26. The same number calls again. ‘Jake wasn’t supposed to get hurt.’ The caller is near a gas station. A phone ping moves between Eastside Fuel and North Road Gas.", "question": "How do you coordinate the response?", "choices": [
                ("Send a unit to each station, stage EMS, request an emergency location ping.", "Mark is found quickly. Jake is in the car, conscious and bleeding.", 12, 0, 0, 2, 1),
                ("Send everything to Eastside Fuel, the closer one.", "Mark is at the other station and is found later.", 2, 0, 5, 1, 0),
                ("Hold units until the ping returns, so sirens do not startle him.", "The ping arrives, but Mark’s phone is already off.", 4, 0, 2, 0, 0)]}
        ]
    },
    {
        "title": "The Crying House", "image": "assets/images/scenario5/crying_house.jpg", "time": "11:48 PM",
        "beats": [
            {"speaker": "INCOMING CALL · 43 CEDAR LANE", "story": "SYSTEM UPDATE · 23:48. 43 Cedar Lane is listed as vacant.\n\nMRS. MARGARITA: ‘I think something is wrong next door. The family moved out last week. I saw a light upstairs and heard a child crying. I went inside to check.’ She found toys, but no child. Units ETA six minutes.", "question": "She is alone inside a vacant house. What do you tell her?", "choices": [
                ("Tell her to leave immediately and wait outside in the light.", "She moves toward the stairs. A floorboard creaks below.", 10, 0, 0, 1, 1),
                ("Ask her to follow the sound and report its location without touching anything.", "The crying stops when she freezes and starts when she moves. She finds something under the bed.", 2, 1, 0, 1, 1),
                ("Tell her to search the room carefully for the child.", "She tears through the room and closet. She is shaking.", -6, 2, 0, 1, -1)]},
            {"speaker": "BACKGROUND · FOOTSTEPS BELOW", "story": "She finds a small necklace under the bed. The crying comes from the pendant, then changes into a woman’s recorded voice: ‘Please… somebody help me…’ A floorboard creaks downstairs. Units are three minutes away.", "question": "The pendant may be evidence, and someone may be downstairs. What now?", "choices": [
                ("Tell her to pick up the necklace and bring it outside.", "Her fingerprints are on it, and the recording may restart.", -4, 1, 0, 0, -1),
                ("Tell her not to touch it and get ready to leave.", "She steps back. The item remains for police.", 8, 0, 0, 0, 1),
                ("Ask her to stay near it and listen for more.", "Footsteps get closer. The necklace is gone when police arrive.", -8, 2, 0, 0, -2)]},
            {"speaker": "CALLER · WHISPERING", "story": "Slow steps climb the stairs and stop at the landing. Mrs. Margarita cannot see who it is. The front door is at the bottom of the main stairs. Units are two minutes away.", "question": "How can she stay safe?", "choices": [
                ("Lock herself in the child’s room, stay low, and keep the line open.", "The steps stop at the door. Sirens sound; the person retreats.", 10, 0, 0, 0, 1),
                ("Go quickly down the main stairs to the front door.", "She gets out, but someone sees her face from the kitchen.", 4, 2, 0, 1, 0),
                ("Hide in the closet and stay silent.", "The closet handle turns, then stops when sirens start.", 4, 1, 0, 0, 0)]},
            {"speaker": "OFFICER · REQUESTING A DESCRIPTION", "story": "Police find staged toys; the family had no child. Missing woman Lena vanished three months ago. The pendant contains a recording device with many voices, if it remains. Mrs. Margarita remembers a man nearby wearing the same necklace.", "question": "How do officers use her description?", "choices": [
                ("Broadcast it now: tall, dark jacket, pendant on a cord.", "A unit finds a matching man within minutes.", 8, 0, 0, 3, 1),
                ("Take a full statement first, then broadcast a better description.", "The description improves, but time passes and he is gone.", 4, 0, 10, 2, 0),
                ("Ask her to walk the street with an officer to look for him.", "She is outside at night near the man she fears.", -6, 2, 0, 1, -1)]}
        ]
    }
]


PLAYER = {"screen": "title", "unlocked": 1, "passed": [], "history": [], "call": 0, "beat": 0, "choices": False, "message": "", "state": {}, "last_choice": 0, "sound": False}


def load_saved_progress():
    try:
        history_file = open("call_history.txt", "r")
        saved_lines = history_file.readlines()
        history_file.close()
    except FileNotFoundError:
        return
    except OSError:
        return

    for line in saved_lines:
        fields = line.strip().split("|")
        if len(fields) == 3:
            completed = fields[1] in ["Best", "Partial"]
        elif len(fields) == 5:
            completed = fields[3] == "1"
        else:
            continue

        try:
            int(fields[2])
        except ValueError:
            continue

        if completed:
            for number in range(len(LEVELS)):
                if LEVELS[number]["title"] == fields[0]:
                    if number + 1 not in PLAYER["passed"]:
                        PLAYER["passed"].append(number + 1)
                    break

    next_level = 1
    while next_level in PLAYER["passed"]:
        next_level += 1
    PLAYER["unlocked"] = min(len(LEVELS), next_level)


load_saved_progress()


def safe(text):
    return escape(str(text)).replace("\n", "<br>")


def button(label, action, value="", disabled=False, class_name="menu-choice"):
    disabled_text = " disabled" if disabled else ""
    value_field = '<input type="hidden" name="value" value="' + safe(value) + '">' if value else ""
    return '<form method="post"><input type="hidden" name="action" value="' + safe(action) + '">' + value_field + '<button class="' + class_name + '"' + disabled_text + '>' + safe(label) + '</button></form>'


def page(body, extra_class=""):
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>911: Every Second Matters</title><link rel="stylesheet" href="/web/style.css"></head><body class="' + extra_class + '"><main class="app-shell">' + body + '</main></body></html>'


def title_page():
    art = "assets/images/title-screen.png"
    body = '<section class="screen title-screen is-active"><img class="title-background" src="/' + art + '" alt=""><div class="title-vignette"></div><div class="title-menu"><div class="title-mark">911</div><div class="title-subtitle">EVERY SECOND MATTERS</div>'
    body += button("Start", "start")
    has_progress = bool(PLAYER["passed"]) or PLAYER["unlocked"] > 1
    body += button("Continue", "continue", disabled=not has_progress)
    body += button("Levels", "levels") + button("Sound: " + ("On" if PLAYER["sound"] else "Off"), "sound") + button("How to play", "help")
    body += '</div></section>'
    return page(body)


def levels_page():
    cards = '<section class="screen levels-screen is-active"><header class="screen-header"><h1>Levels</h1>' + button("Back", "home", class_name="quiet-choice") + '</header><div class="level-list">'
    for i in range(len(LEVELS)):
        level = LEVELS[i]
        opened = i < PLAYER["unlocked"]
        state = "" if opened else " is-locked"
        lock = "" if opened else "<small>LOCKED</small>"
        cards += '<div class="level-card' + state + '" style="background-image:linear-gradient(0deg,rgba(4,7,11,.94),rgba(4,7,11,.2)),url(/' + level["image"] + ')"><span class="card-number">' + ["I", "II", "III", "IV", "V"][i] + '</span><span class="card-name">' + safe(level["title"]) + '</span>' + lock
        if opened:
            cards += '<form method="post"><input type="hidden" name="action" value="start-level"><input type="hidden" name="value" value="' + str(i) + '"><button class="card-open">Open level</button></form>'
        cards += '</div>'
    cards += '</div></section>'
    return page(cards)


def info_page():
    return page('<section class="screen help-screen is-active"><article class="help-copy"><header class="screen-header"><h1>How to play</h1>' + button("Back", "home", class_name="quiet-choice") + '</header><p>Read each call update. When the response prompt appears, choose one of the three options.</p><p>Your decisions change caller safety, response delay, information, trust, score, and the ending. Best and Partial endings unlock the next call.</p><p>Use the numbered choice buttons. Sound is remembered for this session; no audio files are included.</p>' + button("Reset progress", "reset", class_name="quiet-choice") + '</article></section>')


def status_panel():
    st = PLAYER["state"]
    danger = st.get("danger", 0)
    safety = "CRITICAL" if danger >= 5 else "AT RISK" if danger >= 2 else "UNCERTAIN"
    info = st.get("info", 0)
    info_text = "STRONG" if info >= 4 else "PARTIAL" if info >= 2 else "LIMITED"
    return '<aside class="status-panel"><h2>INCIDENT STATUS</h2><p>CALLER SAFETY <b>' + safety + '</b></p><div class="status-rule"></div><p>RESPONSE DELAY <b>' + str(st.get("delay", 0)) + ' MIN</b></p><p>INFORMATION <b>' + info_text + '</b></p><p>CALLER TRUST <b>' + str(st.get("trust", 0)) + '</b></p><hr><p>LINE STATUS <b>OPEN</b></p></aside>'


def call_page():
    level = LEVELS[PLAYER["call"]]
    beat = level["beats"][PLAYER["beat"]]
    css_level = "level-" + str(PLAYER["call"] + 1)
    body = '<section class="screen scenario-screen is-active ' + css_level + '"><img class="level-image" src="/' + level["image"] + '" alt=""><div class="level-vignette"></div><div class="film-grain"></div><div class="level-topline"><time>' + safe(level["time"]) + '</time><span>LINE OPEN</span></div>'
    body += status_panel() + '<article class="narration-panel"><div class="speaker-name">' + safe(beat["speaker"]) + '</div><div class="dialogue-lines">' + safe(beat["story"]) + '</div>'
    if PLAYER["message"]:
        body += '<div class="choice-result">' + safe(PLAYER["message"]) + '</div>'
    if PLAYER["choices"]:
        body += '<section class="response-area"><div class="response-label">YOUR RESPONSE</div><div class="decision-prompt">' + safe(beat["question"]) + '</div><div class="choice-list">'
        for i in range(len(beat["choices"])):
            label = beat["choices"][i][0]
            body += '<form method="post"><input type="hidden" name="action" value="choose"><input type="hidden" name="value" value="' + str(i) + '"><button class="choice-line"><span>' + str(i + 1) + '</span>' + safe(label) + '</button></form>'
        body += '</div></section>'
    else:
        body += '<section class="response-area"><div class="response-label">DISPATCH UPDATE</div><p class="decision-prompt">Read the update. Continue when you are ready to respond.</p>' + button("Continue", "reveal", class_name="advance-button") + '</section>'
    body += '</article><footer class="level-footer">911 EMERGENCY OPERATIONS <span>STAY CALM · KEEP THE CALLER SAFE</span><span>DECISION ' + str(PLAYER["beat"] + 1) + ' / 4</span></footer></section>'
    return page(body, css_level)


def ending_page():
    level = LEVELS[PLAYER["call"]]
    record = PLAYER["history"][-1]
    image = level["image"]
    body = '<section class="screen ending-screen is-active level-' + str(PLAYER["call"] + 1) + '"><img class="level-image ending-image" src="/' + image + '" alt=""><div class="ending-vignette"></div><article class="ending-copy"><div class="ending-quality">' + safe(record["quality"]) + '</div><h1>' + safe(record["outcome"]) + '</h1><p>' + safe(record["result"]) + '</p><div class="ending-score">Score <b>' + str(record["points"]) + '</b></div><div class="ending-actions">'
    if record["quality"] != "Bad" and PLAYER["call"] < len(LEVELS) - 1:
        body += button("Next level", "next", class_name="ending-button")
    body += button("Retry", "retry", class_name="ending-button") + button("Menu", "home", class_name="ending-button") + '</div></article></section>'
    return page(body)


def result_for_call():
    idx = PLAYER["call"]
    st = PLAYER["state"]
    final_choice = PLAYER["last_choice"]
    if idx == 0:
        if st["danger"] <= 1:
            return "Best", "HEARD IN TIME", "She is found alive with minor injuries. The suspect is arrested.", 25
        if st["danger"] <= 4:
            return "Partial", "TOO MANY SECONDS", "She is badly hurt, but alive. Officers secure the apartment.", 20
        return "Bad", "THE QUIET LINE", "Units arrive late or leave. She is critically injured and the man is gone.", 0
    if idx == 1:
        if st["danger"] <= 2:
            return "Best", "QUIET UNTIL THEY CAME", "Daniel and Mrs. Anna are safe. Officers identify the neighbor.", 40
        if st["danger"] <= 5:
            return "Partial", "HE KNEW MY NAME", "Daniel is safe but shaken. Mrs. Anna is injured; the men escape for now.", 30
        return "Bad", "THE WET RAIL", "Dangerous choices leave Daniel and Mrs. Anna at risk as police arrive.", 0
    if idx == 2:
        if final_choice == 0:
            return "Best", "THE CONFESSION IS COMPLETE", "Police reach him alive. Investigators find Emily.", 50
        return "Bad", "THE CONNECTION IS LOST", "He disconnects before an exact location is found. Police continue searching.", 0
    if idx == 3:
        if st["delay"] <= 5 and final_choice == 0:
            return "Best", "EVERYONE IS FOUND", "Both are found. Jake gets medical help and Mark cooperates.", 40
        if st["delay"] <= 12:
            return "Partial", "ONE FRIEND IS STILL MISSING", "Mark is found, but Jake’s location is still unknown.", 10
        return "Bad", "THE LOST OPPORTUNITY", "Help came late and Jake’s condition worsens.", 0
    if st["danger"] >= 4:
        return "Bad", "THE OPEN DOOR", "Mrs. Margarita is confronted and injured; the man escapes.", 0
    if st["evidence"] < 0 or st["delay"] >= 10:
        return "Partial", "THE SOUND WITHOUT A SOURCE", "Mrs. Margarita is safe, but evidence is lost or the lead arrives too late.", 25
    return "Best", "HE WAS WEARING IT", "She is safe, the recording device is recovered, and a suspect is located.", 40


def record_ending():
    quality, outcome, text, bonus = result_for_call()
    total = PLAYER["state"]["points"] + bonus
    record = {"call": LEVELS[PLAYER["call"]]["title"], "quality": quality, "outcome": outcome, "result": text, "points": total}
    PLAYER["history"].append(record)
    try:
        file = open("call_history.txt", "a")
        file.write(record["call"].replace("|", "/") + "|" + quality + "|" + str(total) + "\n")
        file.close()
    except OSError:
        pass
    if quality != "Bad":
        if PLAYER["call"] + 1 not in PLAYER["passed"]:
            PLAYER["passed"].append(PLAYER["call"] + 1)
        PLAYER["unlocked"] = max(PLAYER["unlocked"], min(len(LEVELS), PLAYER["call"] + 2))
    return record


class GameHandler(BaseHTTPRequestHandler):
    def respond(self, content, content_type="text/html; charset=utf-8", status=200):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        if self.path == "/" or self.path == "/web/":
            self.respond(page_for_screen().encode("utf-8"))
            return
        path = self.path.split("?", 1)[0].lstrip("/")
        allowed = path.startswith("assets/images/") or path == "web/style.css"
        if not allowed or ".." in path:
            self.respond(b"Not found", "text/plain", 404)
            return
        try:
            file = open(path, "rb")
            data = file.read()
            file.close()
            content_type = "text/css" if path.endswith(".css") else "image/jpeg" if path.endswith((".jpg", ".jpeg")) else "image/png"
            self.respond(data, content_type)
        except OSError:
            self.respond(b"Not found", "text/plain", 404)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        fields = parse_qs(self.rfile.read(length).decode("utf-8"))
        action = fields.get("action", [""])[0]
        value = fields.get("value", [""])[0]
        self.handle_action(action, value)
        self.send_response(303)
        self.send_header("Location", "/")
        self.end_headers()

    def log_message(self, format, *args):
        return

    def handle_action(self, action, value):
        if action == "home":
            PLAYER["screen"] = "title"
        elif action == "start":
            begin_call(0)
        elif action == "continue":
            next_level = 0
            while next_level < PLAYER["unlocked"] and next_level + 1 in PLAYER["passed"]:
                next_level += 1
            begin_call(min(next_level, PLAYER["unlocked"] - 1))
        elif action == "levels":
            PLAYER["screen"] = "levels"
        elif action == "help":
            PLAYER["screen"] = "help"
        elif action == "sound":
            PLAYER["sound"] = not PLAYER["sound"]
            PLAYER["screen"] = "title"
        elif action == "reset":
            PLAYER.update({"unlocked": 1, "passed": [], "history": []})
            PLAYER["screen"] = "title"
        elif action == "start-level":
            try:
                number = int(value)
                if 0 <= number < PLAYER["unlocked"]:
                    begin_call(number)
            except ValueError:
                PLAYER["screen"] = "levels"
        elif action == "reveal":
            PLAYER["choices"] = True
            PLAYER["screen"] = "call"
        elif action == "choose":
            try:
                number = int(value)
                beat = LEVELS[PLAYER["call"]]["beats"][PLAYER["beat"]]
                if number < 0 or number >= len(beat["choices"]):
                    return
                choice = beat["choices"][number]
                PLAYER["last_choice"] = number
                PLAYER["message"] = choice[1]
                state = PLAYER["state"]
                state["points"] += choice[2]
                state["danger"] += choice[3]
                state["delay"] += choice[4]
                state["info"] += choice[5]
                state["trust"] += choice[6]
                if PLAYER["beat"] == len(LEVELS[PLAYER["call"]]["beats"]) - 1:
                    record_ending()
                    PLAYER["screen"] = "ending"
                else:
                    PLAYER["beat"] += 1
                    PLAYER["choices"] = False
                    PLAYER["screen"] = "call"
            except (ValueError, IndexError):
                PLAYER["screen"] = "title"
        elif action == "next":
            begin_call(min(PLAYER["call"] + 1, PLAYER["unlocked"] - 1))
        elif action == "retry":
            begin_call(PLAYER["call"])


def begin_call(number):
    PLAYER["call"] = number
    PLAYER["beat"] = 0
    PLAYER["choices"] = False
    PLAYER["message"] = ""
    PLAYER["last_choice"] = 0
    PLAYER["state"] = {"points": 0, "danger": 0, "delay": 0, "info": 0, "trust": 0, "evidence": 0}
    PLAYER["screen"] = "call"


def page_for_screen():
    screen = PLAYER["screen"]
    if screen == "levels":
        return levels_page()
    if screen == "help":
        return info_page()
    if screen == "call":
        return call_page()
    if screen == "ending":
        return ending_page()
    return title_page()


if __name__ == "__main__":
    print("911: Every Second Matters is available at http://localhost:8000")
    print("Keep this window open while playing. Press Control+C to stop the server.")
    HTTPServer(("127.0.0.1", 8000), GameHandler).serve_forever()
