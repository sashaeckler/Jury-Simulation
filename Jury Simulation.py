import numpy as np


def simulate_trial(
        N=12,  # jury size
        BARD=1.0,  # BARD standard
        sigma=1.0,  # noise in juror perception
        p_guilty=0.6, # prior probability defendant is guilty
        mean = 0
):

    guilty = np.random.rand() < p_guilty # generating a random number between 0-1 and comparing it to p_guilty to decide if defendant is actually guilty or not

    if guilty:
        e = np.random.normal(1.5, 1)  # creating stronger evidence against guilty defendants
    else:
        e = np.random.normal(0, 1)  # creating comparatively weaker evidence against innocent defendants


    individual_decision = e + np.random.normal(mean, sigma, N) # creates N random noise values to be added to e value based on defendant guilt


    votes = individual_decision > BARD # each juror is asked if their signals are greater than the BARD standard, if yes, then the juror will vote guilty


    if votes.all(): # if all jurors voted guilty, the defendant is convicted
        verdict = "convict"
    elif not votes.any(): # if all jurors vote not guilty, the defendant is acquitted
        verdict = "acquit"
    else: # if there is no unanimous vote, the jury is hung
        verdict = "hung"

    return guilty, verdict


def run_simulation(
        trials=10000,
        N=12,
        BARD=1.0,
        sigma=1.0,
        p_guilty=0.6
):
    correct_convictions = 0
    wrongful_convictions = 0
    correct_acquittals = 0
    wrongful_acquittals = 0
    hung = 0

    for trial in range(trials):

        guilty, verdict = simulate_trial(N,BARD, sigma, p_guilty)

        if verdict == "hung":
            hung = hung + 1

        elif verdict == "convict":
            if guilty:
                correct_convictions = correct_convictions + 1
            else:
                wrongful_convictions = wrongful_convictions + 1

        elif verdict == "acquit":
            if guilty:
                wrongful_acquittals = wrongful_acquittals + 1
            else:
                correct_acquittals = correct_acquittals + 1

    return {
        "correct_convictions": correct_convictions,
        "wrongful_convictions": wrongful_convictions,
        "correct_acquittals": correct_acquittals,
        "wrongful_acquittals": wrongful_acquittals,
        "hung_juries": hung
    }



results = run_simulation(
    trials=10000,
    N=12,
    BARD=1.0,
    sigma=1.0,
    p_guilty=0.6
)

print(results)