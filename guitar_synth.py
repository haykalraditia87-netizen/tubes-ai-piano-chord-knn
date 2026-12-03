import numpy as np
import sounddevice as sd

SAMPLE_RATE = 44100

CHORD_FREQS = {
    "C":  [130.81, 164.81, 196.00, 261.63, 329.63],
    "G":  [98.00, 146.83, 196.00, 246.94, 293.66],
    "Am": [110.00, 164.81, 220.00, 261.63, 329.63],
    "F":  [87.31, 130.81, 174.61, 220.00, 261.63],
    "Em": [82.41, 123.47, 164.81, 196.00, 246.94],
    "D":  [146.83, 220.00, 293.66, 369.99],
}

class ContinuousPianoSynth:
    def __init__(self):
        self.phases = {chord: np.zeros(len(freqs), dtype=np.float32) for chord, freqs in CHORD_FREQS.items()}
        self.gains = {chord: 0.0 for chord in CHORD_FREQS}
        self.target_chord = None
        
        self.stream = sd.OutputStream(
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype='float32',
            callback=self._audio_callback
        )
        self.stream.start()

    def _audio_callback(self, outdata, frames, time_info, status):
        t = np.arange(frames, dtype=np.float32)
        mix = np.zeros(frames, dtype=np.float32)

        for chord, freqs in CHORD_FREQS.items():
            target_gain = 1.0 if chord == self.target_chord else 0.0
            current_gain = self.gains[chord]

            if current_gain < 0.0005 and target_gain == 0.0:
                self.gains[chord] = 0.0
                continue

            alpha = 0.25 if target_gain > current_gain else 0.04
            next_gain = current_gain + alpha * (target_gain - current_gain)
            gain_envelope = np.linspace(current_gain, next_gain, frames, dtype=np.float32)
            self.gains[chord] = next_gain

            chord_wave = np.zeros(frames, dtype=np.float32)
            for idx, freq in enumerate(freqs):
                phase_inc = 2.0 * np.pi * freq / SAMPLE_RATE
                phase_arr = self.phases[chord][idx] + phase_inc * t
                
                note = (
                    1.00 * np.sin(phase_arr) +
                    0.45 * np.sin(2.0 * phase_arr) +
                    0.20 * np.sin(3.0 * phase_arr)
                )
                chord_wave += note
                self.phases[chord][idx] = (phase_arr[-1] + phase_inc) % (2.0 * np.pi)

            mix += (chord_wave / len(freqs)) * gain_envelope

        # Penguat volume maksimal (tanh limiter menjaga suara keras tapi tidak pecah)
        outdata[:, 0] = np.tanh(mix * 1.4) * 0.95

    def set_chord(self, chord_name):
        self.target_chord = chord_name

    def close(self):
        self.stream.stop()
        self.stream.close()

synth = ContinuousPianoSynth()

def play_chord(chord_name):
    synth.set_chord(chord_name)

def stop_chord():
    synth.set_chord(None)

def close_audio():
    synth.close()