import pretty_midi

# Notes (90 just means that I dont have a servo for that note)
NOTE_MAP = {
    "A_1": 90,  "AS_1": 90, "B_1": 90,
    "C_2": 90,  "CS_2": 90, "D_2": 90, "DS_2": 90, "E_2": 90,
    "F_2": 0,   "FS_2": 1,  "G_2": 2,  "GS_2": 3,
    "A_2": 4,   "AS_2": 5,  "B_2": 6,
    "C_3": 7,   "CS_3": 8,  "D_3": 9,  "DS_3": 10, "E_3": 11,
    "F_3": 12,  "FS_3": 13, "G_3": 14, "GS_3": 15,
    "A_3": 16,  "AS_3": 17, "B_3": 18,
    "C_4": 19,  "CS_4": 20, "D_4": 21, "DS_4": 22, "E_4": 23,
    "F_4": 24,  "FS_4": 25, "G_4": 26, "GS_4": 27,
    "A_4": 28,  "AS_4": 29, "B_4": 30,
    "C_5": 31,  "CS_5": 32, "D_5": 33, "DS_5": 34, "E_5": 35,
    "F_5": 36,  "FS_5": 37, "G_5": 38, "GS_5": 39,
    "A_5": 40,  "AS_5": 41, "B_5": 42,
    "C_6": 43,  "CS_6": 44, "D_6": 45, "DS_6": 46, "E_6": 47,
    "F_6": 90,  "FS_6": 90, "G_6": 90, "GS_6": 90
}

def midi_to_absolute_ms_with_flag(midi_file):
    """
    Outputs:
    {NOTE_NUMERIC, start_time_ms, duration_ms, false}
    """
    pm = pretty_midi.PrettyMIDI(midi_file)
    
    all_notes = []
    for inst in pm.instruments:
        for note in inst.notes:
            all_notes.append(note)
    
    notes_sorted = sorted(all_notes, key=lambda n: n.start)

    entries = []
    for note in notes_sorted:
        name = pretty_midi.note_number_to_name(note.pitch).replace('#', 'S')
        letter, octave = name[:-1], name[-1]
        formatted = f"{letter}_{octave}"

        start_ms = int(round(note.start * 1000))
        dur_ms = int(round((note.end - note.start) * 1000))

        numeric_note = NOTE_MAP.get(formatted, 90)
        entries.append((numeric_note, start_ms, dur_ms, False))

    return entries

if __name__ == "__main__":
    # Copy and paste path to midi file here
    midi_path = r"C:\Users\jlean\Downloads\Rude Buster Mk3.mid"
    
    try:
        entries = midi_to_absolute_ms_with_flag(midi_path)
    except Exception as e:
        print("Error reading MIDI:", e)
        import sys
        sys.exit(1)

    print(f"Total notes: {len(entries)}\n")
    for num, start_ms, dur_ms, flag in entries:
        print(f"{{{num}, {start_ms}, {dur_ms}, false}},")