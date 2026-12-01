# **Final Year Project - Year 4 Software Development**
*By Mark Lambert - C00192497*

*Supervisor: Paul Barry*

---
# Guitar Chord Detection

Repo for Final year project for Year 4 Software Development: a tool for detecting guitar chords from audio, built with Python and librosa

# Installation
## Prerequisites
- Python 3.14 or newer
- Jupyter lab or your IDE of choice
- For live recording, a working microphone
- A tuned guitar!
- Install the required packages from the repo root using ```pip install -r requirements.txt```

## Clone the Repository
```bash
    git clone https://github.com/lambert-27/fretwave-chord-trainer.git
    cd fretwave-chord-trainer
```

## Project files

- `fretwave/` - Chord and onset detection code
- `notebooks/` - research and prototype notebooks
- `tests/` - unit tests
- `data/` - audio clips and chord diagram images

# Iteration 1

The first iteration explores the functionality of `librosa`, with the aim of using it in a practice tool that helps beginners work on the skill of changing cleanly between guitar chords

## Features Explored

- **Chord recognition:** `chord_detect.py` analyses audio with librosa's chroma features and compares the average pitch-class profile with a small set of chord templates: C, G, D, Dm, E, Em, Am, F and A. It uses cosine similarity to choose the closest match
- **Audio input and recording:** The prototype can record from the computer's default microphone and save a WAV clip for analysis
- **Chord-change timing research:** The notebooks investigate onset detection as a way to measure when chords are played. `librosa.frames_to_time` can be applied in future iterations to detect transition times between chords
- **Chord Prompting:** The final release goal, explores user interaction with the chord detection algorithms. Prints three random chords, begins the recording process and when finished, detects the chords and if the strummed chords matched the prompted chords



This iteration is a research prototype, intended to be explored using the notebooks. Its chord template set is small and focuses on beginner-friendly chords

## Running the prototype

The notebooks in the `notebooks/` folder can be opened in JupyterLab or another Jupyter-compatible IDE.

Open `chord_prompt_notebook.ipynb` to run the chord prompt: it shows three chord diagrams, records your strumming, then reports whether each detected chord matched the prompted one

## Files

- `1.1_librosa_research.ipynb` - initial experimentation with librosa and prototype development
- `chord_detect.py` - Chord detection prototype extracted from research notebook, includes functions defined for recording, chord and onset detection
- `chord_prompt_notebook.ipynb` - Prints three random chord images shown as chord diagrams to the user, begins recording and on completion analyses
- `1.2_onset_detection_research.ipynb` and `1.3_onset_detection_applied.ipynb` - research and experiments with librosa's `onset_detect` function
  - `chord_detect_tests.py` - unit tests for `chord_detect.py`, run with `python -m unittest discover tests` from the repo root (WIP)
- `clips/` - audio clips used for testing and development, and the folder where recordings are saved
- `chords/` - 9 chord diagram jpg files used in `chord_prompt_notebook.ipynb` to prompt the user with three random chords

## Known limitations

- Works on recorded clips only, no real-time detection
- Recording is stopped by interrupting the kernel (the stop button in Jupyter Notebook)
- `check_chords` marks a chord correct regardless of its similarity score. Setting a minimum boundary on score increases algorithm confidence
- Open-position major and minor chords only. No barre chord variants, sevenths etc

# Iteration 2

The second iteration expands on the concepts explored in iteration 1. The `chord_templates` dictionary has been expanded by extracting just the minor and major chord structures (Root, Major/Minor Third, Perfect Fifth) and cyclically rotating the the major and minor templates by 1 position for each of the twelve notes in the pitch class.

The onset detection logic has also been refined. Chord strum starts are detected using `librosa.rms`which computes the energy using Root Mean Square. This was the primary area of concern for iteration 2 and was refined over a few notebooks. RMS is now used to measure onsets based on their attack for strum starts, and a decay in strum ends. The logic for each detection has been separated into single purpose functions `get_strum_starts`, `get_strum_ends`, `get_transition_ends` and `get_onsets` 

With the new found onsets, we know that the first onsets are for a chord segment because rms always starts with detecting the first strum, and the second onsets are for a transition, therefore, by using the modulo operator, we can check if the index is even or odd and append the two onsets to a `strum_group` list of tuples or a `transition_group` of tuples, cleanly segmenting the onsets into two easily iterable lists of onsets, ready for analysis

## Features Explored

- **Onset detection:** the basic onset detection used for iteration 1 is analysed by plotting the onsets ontop of the audiowave, visually highlighting the current issues with the detection. The results of the analysis were used to refine the preveious solution by incorprating rms to reliably detect strum starts 
- **Chord template expansion:** the set of `chord_templates` in `chord_detect.py` have been expanded by using cyclical array rotation on two vectors `maj_template` and `min_template` each of which hold the 12 length vector for a major chord (Root, Major Third, Perfect Fifth) and a minor chord (Root, Minor Third, Perfect Fifth)
- **RMS onset detection**: reading the energy by using RMS at a single frame missed 3 of the 9 chords in `all_chords.wav`, because an onset marks the start of an attack, where the attack hasn't peaked yet. `get_strum_starts` now takes the peak RMS over a window of frames after each raw onset and compares it to the RMS from a slice of the frames earlier. `get_transition_ends` marks where each strum ends by finding the first frame after the segment's peak RMS that falls below a decay ratio (set to 0.6 for this release)
- **Strum and Transition segments:** Strum slices that are used for chord detection are now kept seperate from the transition onsets. This yields a more accurate chord score that isn't affected by the decay cutoff
- **Transition times:** `get_transition_times` converts each transition from frames to seconds 
- **Skill level assessment:** `skill_levels.py` defines beginner, intermediate and advanced levels each with a chord accuracy and transition time threshold. `estimate_skill` averages the chord scores and transition times of a clip and returns the skill level that the averages fall within
- **Chord prompt notebook:** The `chord_prompt_notebook` notebook is brought into the second release as a primary hub for testing the current detection logic. It now prints the transition times and estimates skill level after recording stops

## Files
- `2.1_onset_detection_refinement` - Onset detection from iteration 1 is analysed and refined
- `2.2-chord_detection_notebook-extended` - The refined onset detection from the previous notebook is executed on a clip and compared against the previous iterations performance
- `2.3_chord_template_generation` - The `chord_templates` dictionary is expanded to eliiminate hard-coded chord templates
- `2.4_assessing_skill_level` - Skill level dictionaries with chord accuracy thresholds prototyped and tested against detected chord scores
- `2.5_rms_onset_refinement` - The RMS strum start detection is investigated after supervisor tested program and sent results, and transition onsets and times are added
- `2.6-skill_level_assumption` - Transition times are added to the skill levels and estimate_skill is tested on two clips
- `skill_levels.py` - Contains a skill level dictionary, chord_accepted, transition_accepted and estimate_skill 
  
## Known limitations
- Skill thresholds and transition targets are working examples that haven't been tested against beginner, intermediate and advanced players
- `estimate_skill` divides by the number of detected chords and transitions, clips without any onsets will produce a division by zero error. The estimation of skill is still very basic
- Chord templates cover major and minor chords only

## Author

**Mark Lambert C00192497**
- Email: [marklambert123@gmail.com](mailto:marklambert123@gmail.com)
- College Email: [c00192497@setu.ie](mailto:c00192497@setu.ie)
