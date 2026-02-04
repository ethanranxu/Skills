import argparse
import os
import sys
import numpy as np
import librosa
from midiutil import MIDIFile

def main():
    parser = argparse.ArgumentParser(description='Convert audio melody to MIDI using Librosa.')
    parser.add_argument('input_file', help='Path to the input audio file (MP3, WAV, etc.)')
    parser.add_argument('--output', '-o', help='Directory to save the output MIDI file. Defaults to input file directory.')
    parser.add_argument('--bpm', type=int, default=120, help='Tempo in BPM (default: 120). Note: This does not detect tempo, just sets the MIDI file tempo.')
    
    args = parser.parse_args()
    
    input_path = os.path.abspath(args.input_file)
    if not os.path.exists(input_path):
        print(f"Error: Input file not found: {input_path}")
        sys.exit(1)
        
    if args.output:
        output_dir = os.path.abspath(args.output)
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
    else:
        output_dir = os.path.dirname(input_path)
    
    filename = os.path.splitext(os.path.basename(input_path))[0]
    output_path = os.path.join(output_dir, f"{filename}.mid")
    
    print(f"Loading audio: {input_path}")
    try:
        y, sr = librosa.load(input_path, sr=None)
    except Exception as e:
        print(f"Error loading audio: {e}")
        sys.exit(1)

    print("Detecting pitch (this may take a while)...")
    
    # Extract pitch using probabilistic YIN (pYIN)
    # fmin=note_to_hz('C2'), fmax=note_to_hz('C7') approx range
    f0, voiced_flag, voiced_probs = librosa.pyin(y, fmin=librosa.note_to_hz('C2'), fmax=librosa.note_to_hz('C7'), sr=sr)
    
    # Replace NaNs with 0
    f0 = np.nan_to_num(f0)
    
    # Convert frequency to MIDI numbers
    midi_notes = librosa.hz_to_midi(f0)
    
    # Round to nearest integer to get semitones
    midi_notes_rounded = np.round(midi_notes)
    
    # Create MIDI object
    track = 0
    channel = 0
    time = 0   # In beats
    tempo = args.bpm  # In BPM
    
    MyMIDI = MIDIFile(1)
    MyMIDI.addTempo(track, time, tempo)

    # Frame processing
    # librosa.pyin uses hop_length=512 default
    hop_length = 512
    frame_time_sec = hop_length / sr
    
    # Convert seconds to beats
    # beats = seconds * (BPM / 60)
    beats_per_frame = frame_time_sec * (tempo / 60)
    
    current_note = None
    note_start_time = 0
    
    print("Generating MIDI events...")
    
    min_note_duration = 0.1 # beats, filter out very short glitches
    
    for i, note in enumerate(midi_notes_rounded):
        is_voiced = voiced_flag[i]
        
        if is_voiced and note > 0:
            if current_note is None:
                # Note On
                current_note = int(note)
                note_start_time = i * beats_per_frame
            elif int(note) != current_note:
                # Note Change: Off old, On new
                duration = (i * beats_per_frame) - note_start_time
                if duration >= min_note_duration:
                    MyMIDI.addNote(track, channel, current_note, note_start_time, duration, 100)
                
                current_note = int(note)
                note_start_time = i * beats_per_frame
        else:
            if current_note is not None:
                # Note Off
                duration = (i * beats_per_frame) - note_start_time
                if duration >= min_note_duration:
                    MyMIDI.addNote(track, channel, current_note, note_start_time, duration, 100)
                current_note = None

    # Handle last note
    if current_note is not None:
        duration = (len(midi_notes_rounded) * beats_per_frame) - note_start_time
        MyMIDI.addNote(track, channel, current_note, note_start_time, duration, 100)

    try:
        with open(output_path, "wb") as output_file:
            MyMIDI.writeFile(output_file)
        print(f"Success! MIDI file saved to: {output_path}")
    except Exception as e:
        print(f"Error saving MIDI file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
