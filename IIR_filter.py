from scipy import signal
import numpy as np
import matplotlib.pyplot as plt
import sys
from pathlib import Path
from smstools.models import utilFunctions as UF


def printplot(sos, fs):
    w, h = signal.sosfreqz(sos, worN=8192, fs=fs)  # Frequency response of the biquad cascade, 8192 points, in Hz
    plt.semilogx(w, 20 * np.log10(np.abs(h)))  # Magnitude in dB on a log frequency axis
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude (dB)")
    plt.xlim(20, 20000)


def butterwFilter(fc_hz, fs, order, ftype):
    sos = signal.butter(order, fc_hz, ftype, output='sos', fs=fs)  # Design a digital Butterworth filter as second-order sections

    return sos  # Return the biquads: one row of [b0, b1, b2, a0, a1, a2] per 2nd-order section


def get_filter(fs):
    filterType = int(input("type 1 for low pass or 2 for high pass "))

    if filterType == 1:
        fc_hz = int(input("in what freq between 20Hz and fs/2 do you want to apply the low pass filter? "))
        order = int(input("in what order? "))
        sos = butterwFilter(fc_hz, fs, order, 'lowpass')  # Design the low-pass as a biquad cascade

    elif filterType == 2:
        hpFreq = int(input("in what freq between 20Hz and fs/2 do you want to apply the high pass filter? "))
        order = int(input("in what order? "))
        sos = butterwFilter(hpFreq, fs, order, 'highpass')  # Design the high-pass as a biquad cascade

    else:
        sys.exit("pick 1 or 2 ")

    return sos  # Pass the second-order sections back to main()


def main():
    if len(sys.argv) < 2:
        sys.exit("I need an audio file to filter")

    f_name = Path(sys.argv[1])  # Get the input audio file path from the command line

    if not f_name.exists():
        sys.exit(f"can't find {f_name}")

    input_file = f_name

    fs, x = UF.wavread(input_file)  # Read the WAV file and retrieve its sample rate and audio samples

    sos = get_filter(fs)  # Design the filter from the user's choices

    y = signal.sosfilt(sos, x)  # Run the audio through the biquads in series (stable even at high orders and low cutoffs)

    outName = f"{f_name.stem}_filtered.wav"  # Create an output filename based on the original filename

    UF.wavwrite(y, fs, str(outName))  # Write the filtered audio to a new WAV file
    printplot(sos, fs)  # Display the filter's frequency response
    plt.show()


if __name__ == "__main__":
    main()