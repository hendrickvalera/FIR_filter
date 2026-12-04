# FIR and IIR filters

Two simple command-line tools that load a WAV file, apply a high-pass or low-pass filter, save the result and plot the frequency response.

## FIR_filter.py

A linear-phase FIR filter.

- The low-pass is a sinc kernel with a Hamming window, normalized so the DC gain is 1.
- The high-pass uses spectral inversion: delta minus the low-pass, i.e. the original minus the lows.
- Kernels are odd-length (M = 4001), so the center tap lines up with the delta.
- Filtering uses FFT convolution.

## IIR_filter.py

A Butterworth IIR filter, you pick the order.

- The filter is designed and run as second-order sections (SOS): a cascade of biquads.
- Each biquad adds 12 dB/oct, so an 8th-order filter is 4 biquads in series.
- SOS stays numerically stable at high orders and low cutoffs. In the single-polynomial (b, a) form, the same filter can become unstable: an 8th-order high-pass at 40 Hz (fs = 48 kHz) blows up.
- The magnitude response is plotted in dB on a log frequency axis.

## FIR vs IIR

| | FIR | IIR (Butterworth) |
|---|---|---|
| Phase | Linear | Nonlinear |
| Latency | (M-1)/2 samples (~45 ms at 44.1 kHz) | Near zero |
| Cost | 4001 taps | 2 poles and 2 zeros per biquad |

## How to use

    python FIR_filter.py path/to/file.wav
    python IIR_filter.py path/to/file.wav

Each script asks for the filter type and cutoff frequency (the IIR also asks for the order). It saves `<name>_filtered.wav` and shows the frequency response.

## Requirements

numpy, scipy, matplotlib, and sms-tools (https://github.com/MTG/sms-tools).
