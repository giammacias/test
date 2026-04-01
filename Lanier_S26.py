from psychopy import visual, core, event, gui
import random

# ----------------------------
# PARTICIPANT INFO
# ----------------------------
info = {"Participant ID":"","Researcher":["NAME 1","NAME 2","NAME 3","NAME 4","NAME 5"]}
dlg = gui.DlgFromDict(info)
if not dlg.OK:
    core.quit()

# ----------------------------
# WINDOW
# ----------------------------
win = visual.Window(fullscr=True, color='black', units='norm')
mouse = event.Mouse(visible=True)

text_left = visual.TextStim(win, height=0.035, wrapWidth=1.2, alignText='left')
text_center = visual.TextStim(win, height=0.06)
word_stim = visual.TextStim(win, height=0.10)
fixation = visual.TextStim(win, text='+', height=0.06)

# ----------------------------
# CONSENT (FULL TEXT)
# ----------------------------
text_left.text = """INFORMED CONSENT

You are invited to participate in a study being conducted by undergraduate student Lebron Lanier of the Psychology area of Saint Xavier University. This study is approved by the Institutional Review Board of Saint Xavier University, and a copy of the official IRB stamp of approval should appear on this consent form. The University requires that you give your consent before participating in this study.

Key Information: In this study you will be asked to complete recognition tasks in the psychology wing of Saint Xavier University. The experiment will take you no more than 60 minutes. You will be asked to review a set of words, then after a short period of time you will be shown words one at a time and will have to determine whether or not the current word is old or new. After the recognition task, you will be asked to complete a demographics form, as well as a questionnaire that measures adverse childhood experiences. The data will be locked and stored in G303-A. No identifying information will be attached to your data from this study, so your participation will be anonymous. The SONA system does record identity information so that you can be awarded partial course credit in your psychology course, but this will not be attached to your data and will not be connected to a repository such as OSF or presented at regional and or/national conferences; furthermore, all data will be reported in aggregate form only. You may receive groups results of this study after Spring 2026 by contacting Lebron Lanier at lanier.l01@mymail.sxu.edu or Dr. Gia M Macias at gmacias@sxu.edu.

Risks and Benefits: The experiments involve no risks beyond those presented in daily life, however, the provided questionnaire may bring up sensitive or emotionally uncomfortable memories. Links to counseling center resources will be available at the end of the study. In terms of benefits, your data may help further our understanding of development and cognition.

Consent: Your participation in this study is completely voluntary and you are free to withdraw at any time without negative consequences. You will receive 2 units of credit for your participation in your psychology course for partial course credit. Please feel free to ask any questions you have now. Should questions concerning the study arise at a later date, please do not hesitate to contact the principal investigator (Lebron Lanier), or in the event of a research-related concern or injury, please contact the Institutional Review Board at irb@sxu.edu.

Press Y = Yes, I consent
Press N = No
"""
text_left.draw()
win.flip()

while True:
    key = event.waitKeys()[0].lower()
    if key == 'y':
        break
    elif key == 'n':
        core.quit()

# ----------------------------
# WORD LISTS
# ----------------------------
threat_words = [
"ABANDON","ABUSE","ALARMED","AMBUSH","AMPUTATION","ANXIOUS","ASSAIL","ASSAULT","ATTACK","BLOOD",
"BRUTAL","BURN","CATASTROPHE","CHEATED","CHOKE","COLLISION","CONDEMN","CRASH","CRIMINAL","CRUSHED",
"DANGER","DEAD","DEATH","DEPRESSED","DIVORCE","DREAD","DROWNING","EMERGENCY","FELONY","FRIGHTENED",
"GANG","GUILT","HARASSMENT","HELPLESS","HORROR","ILLEGAL","INCAPABLE","INFECTION","INFLICT","KILL",
"LIAR","LONELINESS","LOSS","MOURN","NIGHTMARE","OFFENDED","PAIN","PAINFUL","PUNCH","PUNISHMENT",
"RAGE","RAPE","SCARY","SCREAM","SHAME","SHOCK","SHOT","SLAP","SPANK","STAB",
"STRANGLE","SUFFERING","TERRIFIED","TERROR","THIEF","THREATEN","TORTURE","TRAPPED","TUMOR","UNLAWFUL",
"UNLOVED","VIOLENT"
]

neutral_words = [
"WRAP","ABSTRACT","BANANA","BASE","BEAR","BROCCOLI","BENCH","CARPET","CATALOG","CHAIR",
"CHAPEL","COMB","CIRCLE","COMPUTER","COPY","COUNTY","CURL","DEFINITION","CURTAIN","DETERGENT",
"DESK","DRAWER","DUSTBIN","EMBLEM","FADE","FEBRUARY","FLOWER","FORMAT","FOAM","GLOBE",
"GARDEN","GRAPHIC","LAMP","LEMON","LITER","MILK","METER","MILL","MIRROR","MELT",
"MOUSE","ORANGE","PAINTING","STAMP","PINEAPPLE","PLATE","STAR","PROP","RAISIN","SEEM",
"STOVE","TIGER","TOAST","VITAMIN","VEGETABLE","WALL","STRAWBERRY","WINTER","DAMP","TRIM",
"KNIT","ODDS","EASE","VINE","EDIT","UPON","FOIL","DUTY","HIRE","GLAD",
"URGE","STUB"
]

random.shuffle(threat_words)
random.shuffle(neutral_words)

# ----------------------------
# TASK
# ----------------------------
for trial in range(6):

    text_center.text = f"TRIAL {trial+1} OF 6\nPress SPACE"
    text_center.draw()
    win.flip()
    event.waitKeys(keyList=['space'])

    idx = trial * 12

    study = threat_words[idx:idx+6] + neutral_words[idx:idx+6]
    new   = threat_words[idx+6:idx+12] + neutral_words[idx+6:idx+12]

    random.shuffle(study)

    for word in study:
        word_stim.text = word
        word_stim.draw()
        win.flip()
        core.wait(1)

        fixation.draw()
        win.flip()
        core.wait(0.5)

    recog = [(w,"old") for w in study] + [(w,"new") for w in new]
    random.shuffle(recog)

    for word,cond in recog:

        text_center.text = "Z = WAS in list\nM = NOT in list"
        text_center.pos = (0,0.3)
        text_center.draw()

        word_stim.text = word
        word_stim.draw()
        win.flip()

        event.waitKeys(keyList=['z','m'])

        # TRANSITION
        win.flip()
        core.wait(0.05)
        fixation.draw()
        win.flip()
        core.wait(0.15)

# ----------------------------
# DEBRIEF (Q to exit)
# ----------------------------
text_left.text = """DEBRIEF:

The study is designed to investigate how childhood maltreatment and trauma can lead to worsened memory in adulthood. We used standard recognition tasks, in which participants have to examine a list of words, then decide if the words shown after are new words which weren’t in the list, or old words that were in the lists. Research has shown that childhood maltreatment can impair and worsen cognitive abilities. However, there is less research available discussing the effects of psychological and physical maltreatment on memory outcomes. We investigated how much psychological and physical maltreatment play a role in these negative memory outcomes. We expect to find that psychological and physical maltreatment will predict worsened memory. 

Please do not discuss the tasks you performed today with any student on campus because they might participate in some of our studies in the future. If you have any questions concerning the study at a later date, please do not hesitate to contact the principal investigator, or in the event of a research-related injury, please contact the University’s Institutional Review Board at irb@sxu.edu. You can also obtain the results of the study after the Spring semester of 2026 from the principal investigator

Thank you so much for your participation!

Principal Investigator
Lebron Lanier
lanier.l01@mymail.sxu.edu
"""
text_left.draw()
win.flip()

while True:
    key = event.waitKeys()[0].lower()
    if key == 'q':
        break

win.close()
core.quit()
