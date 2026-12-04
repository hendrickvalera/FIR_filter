
from scipy import signal
import numpy as np
import matplotlib.pyplot as plt
import sys
from pathlib import Path
from smstools.models import utilFunctions as UF


def printplot(b, a, fs):
    w, h = signal.freqz(b, a, fs=fs)  # Calculate the filter's frequency response in Hz
    plt.plot(w, 20 * np.log10(np.abs(h)))  # Convert the magnitude response to decibels and plot it
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude (dB)")
    plt.xlim(0, 20000)


def lowpass(fc_hz, fs, order, ftype):
    b, a = signal.butter(order, fc_hz, ftype, fs=fs)  # Design a digital Butterworth filter

    return b, a  # Return numerator (feedforward) and denominator (feedback) coefficients


def get_filter(fs):
    filterType = int(input("type 1 for low pass or 2 for high pass "))

    if filterType == 1:
        fc_hz = int(input("in what freq between 20Hz and 20kHz do you want to apply the low pass filter? "))
        order = int(input("in what order? "))
        b, a = lowpass(fc_hz, fs, order, 'lowpass')  # Generate low-pass filter coefficients

    elif filterType == 2:
        hpFreq = int(input("in what freq between 20Hz and 20kHz do you want to apply the high pass filter? "))
        order = int(input("in what order? "))
        b, a = lowpass(hpFreq, fs, order, 'highpass')  # Generate high-pass filter coefficients

    else:
        sys.exit("pick 1 or 2 ")

    return b, a  # Pass the filter coefficients back to main()


def main():
    if len(sys.argv) < 2:
        sys.exit("I need an audio file to filter")

    f_name = Path(sys.argv[1])  # Get the input audio file path from the command line

    if not f_name.exists():
        sys.exit(f"can't find {f_name}")

    input_file = f_name

    fs, x = UF.wavread(input_file)  # Read the WAV file and retrieve its sample rate and audio samples

    b, a = get_filter(fs)  # Get the filter coefficients based on the user's choices

    y = signal.lfilter(b, a, x)  # Apply the recursive IIR filter using the numerator and denominator coefficients

    outName = f"{f_name.stem}_filtered.wav"  # Create an output filename based on the original filename

    UF.wavwrite(y, fs, str(outName))  # Write the filtered audio to a new WAV file
    printplot(b, a, fs)  # Display the filter's frequency response
    plt.show()


if __name__ == "__main__":
    main()
