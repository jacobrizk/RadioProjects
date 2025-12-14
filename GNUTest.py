from gnuradio import gr, analog, blocks

# ---------------------------------------------------------
#  Test 1: Simple vector example
# ---------------------------------------------------------
class SimpleVector(gr.top_block):
    """
    Minimal example: push 4 numbers through a flowgraph
    and collect them back into Python.
    """
    def __init__(self):
        gr.top_block.__init__(self, "Simple Vector Example")

        # Source: generates 1,2,3,4 and then stops
        self.src = blocks.vector_source_f([1, 2, 3, 4], repeat=False)

        # Sink: stores samples for Python access
        self.snk = blocks.vector_sink_f()

        # Wire them: src -> sink
        self.connect(self.src, self.snk)


# ---------------------------------------------------------
#  Test 2: Generate a 1 kHz WAV file for EXACTLY 1 second
# ---------------------------------------------------------
class ToneToWav(gr.top_block):
    """
    Generate a 1 kHz sine wave and write exactly 1 second
    of audio to tone_1kHz.wav using GNU Radio 3.10 API.
    """
    def __init__(self):
        gr.top_block.__init__(self, "Tone to WAV Example")

        # Parameters
        samp_rate = 48000       # samples per second
        freq = 1000             # 1 kHz tone
        amplitude = 0.5         # amplitude
        duration_sec = 1.0      # duration of the output WAV file

        # ---- SOURCE ----
        self.src = analog.sig_source_f(
            samp_rate,             # sample rate
            analog.GR_SIN_WAVE,    # waveform type
            freq,                  # frequency
            amplitude,             # amplitude
            0.0                    # DC offset
        )

        # ---- HEAD ----
        # Takes only N samples, then stops the flowgraph
        num_samples = int(samp_rate * duration_sec)
        self.head = blocks.head(gr.sizeof_float, num_samples)

        # ---- SINK ----
        # New GNU Radio 3.10 signature:
        # wavfile_sink(filename, n_channels, sample_rate,
        #              format, subformat, append=False)
        self.sink = blocks.wavfile_sink(
            "tone_1kHz.wav",       # output file
            1,                     # 1 channel (mono)
            int(samp_rate),        # sample rate
            blocks.FORMAT_WAV,     # container type
            blocks.FORMAT_PCM_16,  # encoding type
            False                  # overwrite existing file
        )

        # Wire: src -> head -> sink
        self.connect(self.src, self.head, self.sink)


# ---------------------------------------------------------
#  Main program
# ---------------------------------------------------------
if __name__ == "__main__":

    # ----- Test 1: Simple vector flowgraph -----
    print("=== SimpleVector test ===")
    tb1 = SimpleVector()
    tb1.run()
    data = list(tb1.snk.data())
    print("Output from SimpleVector:", data)

    # ----- Test 2: Tone to WAV -----
    print("\n=== ToneToWav test ===")
    tb2 = ToneToWav()
    tb2.run()
    print("Done! Created tone_1kHz.wav")
