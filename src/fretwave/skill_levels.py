"""
Purpose: Establishes a dictionary of skill level dictionaries, each containing a chord_accuracy_threshold and transition_target time parameter. 
    A chord gets accepted if the chord's similarity score is above their levels accuracy threshold

Author: Mark Lambert

"""
# a dictionary of dictonaries contianing skill levels and the modifiers for each skill level
skill_levels = {
    "beginner" : {
        "chord_accuracy_threshold": 60,
        "transition_target": 2.0,
    },
    "intermediate" : {
        "chord_accuracy_threshold": 75,
        "transition_target": 1.0,
    },
    "advanced": {
        "chord_accuracy_threshold": 90,
        "transition_target": 0.5,
    },
}

def chord_accepted(level, chord_name, chord_accuracy):
    '''
    Accepts or denies a users chord depending on two conditions: their accuracy score and the level of their playing (beginner | intermediate | advanced) 
        Prints an appropriate message for each chord
    
    :param level: the skill level of the user, as a string (beginner | intermediate | advanced)
    :param chord_name: The name of the detected chord
    :param chord_accuracy: The similarity score returned by the chord detection function
    
    '''
    if chord_accuracy < skill_levels[level]["chord_accuracy_threshold"]:
        print(f"Chord accuracy {chord_accuracy:.2f} is below the threshold for {level} guitar players ({skill_levels[level]["chord_accuracy_threshold"]})")
    else:
        print(f"Chord {chord_name} detected!")


def transition_accepted(level, transition_time):
    '''
    Accepts or denies a users chord transition depending on the level of their playing (beginner | intermediate | advanced)
        Prints an appropriate message for each transition

    :param level: the skill level of the user, as a string (beginner | intermediate | advanced)
    :param transition_time: the time taken to change chords, in seconds
    '''
    target = skill_levels[level]["transition_target"]
    if transition_time > target:
        print(f"Transition time {transition_time:.2f}s is slower than the target for {level} guitar players ({target}s)")
    else:
        print(f"Transition of {transition_time:.2f}s is within the target for {level} guitar players!")


def estimate_skill(detected, transition_times):
    '''
    rates average chord accuracy and average transition time
    against each level, and returns the lower of the two levels

    :param detected: list of (chord_name, accuracy) tuples from detect_chords
    :param transition_times: list of transition times in seconds
    '''
    total_accuracy = 0
    for chord, score in detected:
        total_accuracy = total_accuracy + score
    avg_accuracy = total_accuracy / len(detected)

    total_time = 0
    for t in transition_times:
        total_time = total_time + t
    avg_transition = total_time / len(transition_times)

    if avg_accuracy >= skill_levels["advanced"]["chord_accuracy_threshold"] and avg_transition <= skill_levels["advanced"]["transition_target"]:
        return "advanced"
    elif avg_accuracy >= skill_levels["intermediate"]["chord_accuracy_threshold"] and avg_transition <= skill_levels["intermediate"]["transition_target"]:
        return "intermediate"
    else:
        return "beginner"
