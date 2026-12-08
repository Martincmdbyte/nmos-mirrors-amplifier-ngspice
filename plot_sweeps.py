from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# This script reads the text files created by ngspice and turns them into PNG images. The text files contain one pair of values per line.

# This makes the script work even when it is run from another folder.
folder = Path(__file__).resolve().parent


def plot_mirror_currents():

    # Make the main figure and leave room to insert a small zoomed view.
    figure, main_axis = plt.subplots(figsize=(8, 5))
    detail_axis = main_axis.inset_axes([0.48, 0.18, 0.48, 0.35])

    # The ngspice files use amps, while the graph uses microamps.
    amps_to_microamps = 1000000

    mirror_files = [
        ("mirror.txt", "Basic mirror"),
        ("cascode.txt", "Cascode mirror"),
    ]

    for filename, label in mirror_files:
        file_path = folder / filename
        output_voltage, output_current = np.loadtxt(file_path, unpack=True)

        # Convert each current value from amps to microamps.
        output_current_microamps = output_current * amps_to_microamps

        main_axis.plot(output_voltage, output_current_microamps, label=label)
        detail_axis.plot(output_voltage, output_current_microamps)

    # Draw the 20 uA reference line and label both graph axes.
    main_axis.axhline(
        20,
        color="grey",
        linestyle=":",
        linewidth=1,
        label="Reference",
    )
    main_axis.set(
        xlabel="Output voltage (V)",
        ylabel="Output current (µA)",
        title="Copying a 20 µA reference",
    )

    # Show the nearly flat cascode region in the smaller inset graph.
    detail_axis.set(
        xlim=(1, 1.6),
        ylim=(19.95, 21.8),
        title="1.0–1.6 V detail",
    )

    main_axis.legend(loc="upper left")
    main_axis.grid(alpha=0.2)
    figure.tight_layout()

    output_path = folder / "mirror_currents.png"
    figure.savefig(output_path, dpi=160)
    plt.close(figure)


def plot_amplifier_gain():
    """Create a graph of amplifier gain at four gate biases."""

    figure, axis = plt.subplots(figsize=(8, 5))

    gate_biases = ["0.55", "0.60", "0.65", "0.70"]

    for gate_bias in gate_biases:
        filename = f"gain_{gate_bias}.txt"
        file_path = folder / filename

        # Frequency is read from the first column and gain from the second.
        frequency, gain_in_db = np.loadtxt(file_path, unpack=True)

        axis.semilogx(
            frequency,
            gain_in_db,
            label=f"{gate_bias} V gate bias",
        )

    axis.set(
        xlabel="Frequency (Hz)",
        ylabel="Gain magnitude (dB)",
        title="Common-source frequency response",
    )
    axis.grid(alpha=0.25)
    axis.legend()
    figure.tight_layout()

    output_path = folder / "amplifier_gain.png"
    figure.savefig(output_path, dpi=160)
    plt.close(figure)


def main():
    """Generate both plots used in the README."""

    plot_mirror_currents()
    plot_amplifier_gain()


if __name__ == "__main__":
    main()
