# nmos-mirrors-amplifier-ngspice
ngspice simulations of basic and cascode NMOS current mirrors and a common-source amplifier

# NMOS current mirrors and a common-source amplifier

Three ngspice experiments use a 1.8 V supply. The MOSFETs use generic textbook Level 1 parameters. They do not represent a real chip process. All measurements below come from ngspice 47 at 27 °C.

## Key results

- **Cascode mirror:** output resistance rose from 0.535 MΩ to 46.3 MΩ, about 86 times higher than the basic mirror. The cost was headroom: about 0.95 V instead of 0.25 V.
- **Common-source amplifier:** as the gate bias went from 0.55 V to 0.70 V, gain rose from 8.8 dB to 15.7 dB while supply power rose almost sixfold, from 12.6 µW to 74.1 µW.

## Files

| File | What it does |
|---|---|
| `1_basic_mirror.cir` | Basic two-transistor mirror, plus a run with M2's width doubled |
| `2_cascode_mirror.cir` | Four-transistor cascode mirror |
| `3_cs_amplifier.cir` | Common-source amplifier swept across four gate biases |
| `plot_sweeps.py` | Reads the ngspice output files and draws the two plots |
| `mirror.txt`, `mirror_wide.txt`, `cascode.txt` | Output current against output voltage |
| `gain_0.55.txt` … `gain_0.70.txt` | Amplifier gain against frequency for each bias |
| `amplifier_table.txt` | Bias, DC output, power, gain and bandwidth for each bias |

## Reading a netlist

1. Give the circuit a title on the first line. Start a whole-line comment with `*`. A semicolon can introduce a trailing comment on a component line.
2. A source lists its two nodes, then its value. In `Iref vdd d1 20u`, positive current flows from vdd into d1. Node 0 is ground.
3. Resistors and capacitors also take two nodes and a value. For example, `Rload vdd out 20k` connects 20 kΩ between the supply and output.
4. A MOSFET lists drain, gate, source and body in that order, then its model and dimensions. All four body terminals in the cascode connect to ground. The model sets the threshold to 0.45 V, KP to 300 µA/V² and channel-length modulation to 0.1/V. Body effect is zero in this model.
5. Use u for micro, n for nano, p for pico, k for kilo and meg for mega. SPICE reads M as milli.

## Run from the VS Code terminal

Install ngspice for Windows from [ngspice.sourceforge.io](https://ngspice.sourceforge.io). The commands below assume it is installed in `C:\Spice64`.

Download or clone this repository and open its folder as the working directory. Each circuit runs independently. The basic mirror script runs both widths, and the amplifier script runs all four biases automatically.

```powershell
C:\Spice64\bin\ngspice_con.exe -b 1_basic_mirror.cir
C:\Spice64\bin\ngspice_con.exe -b 2_cascode_mirror.cir
C:\Spice64\bin\ngspice_con.exe -b 3_cs_amplifier.cir
python -m pip install numpy matplotlib
python plot_sweeps.py
```

## 1. Basic mirror

M1's drain and gate share node d1. The 20 µA reference sets d1 to 0.6996 V. M2 sees the same gate voltage. Use −i(Vout) to report positive current drawn by M2 from the output test source.

At 0.9 V, M2 draws **20.375 µA**, about **1.87% above** the reference. Channel-length modulation makes the current rise when the output drain voltage exceeds M1's drain voltage. From 0.5 to 1.3 V the current rises from 19.627 to 21.122 µA. Dividing the voltage change by the current change gives **0.535 MΩ**.

Doubling only M2's width from 2 to 4 µm raises its current at 0.9 V to **40.749 µA**. At the same terminal voltages, the Level 1 drain current scales with W/L.

## 2. Cascode mirror

The reference current enters d3 at the top of the reference stack. On the output side M4 limits changes in the drain voltage of M2. From 1.0 to 1.6 V the current changes only from 19.9913 to 20.0042 µA. The resulting **46.3 MΩ** is about **86.5 times** the basic mirror's resistance over its specified interval. These are finite-interval measurements.

![Mirror sweep with detail of the regulated region](mirror_currents.png)

On the 10 mV sweep grid, the cascode first enters **and stays within 1%** of 20 µA at **0.71 V**, through 1.8 V. With a tighter **0.1%** tolerance, it takes **0.90 V**. Current accuracy and transistor saturation are different checks. With the cascode gate at about 1.399 V, the upper transistor reaches its textbook saturation boundary near 1.399 − 0.45 = **0.949 V**. The single output transistor needs only about 0.700 − 0.45 = **0.250 V** to saturate. The extra headroom buys a much flatter output current.

## 3. Common-source amplifier

The resistor drops more DC voltage as the NMOS draws more current. AC 1 makes the simulated output magnitude equal to the small-signal voltage-gain magnitude. The amplifier inverts. Bandwidth is the first falling crossing 3 dB below the measured 1 kHz gain.

| Gate bias (V) | DC output (V) | Supply power (µW) | Gain at 1 kHz (dB) | Bandwidth (MHz) |
|---:|---:|---:|---:|---:|
| 0.55 | 1.660 | 12.59 | 8.83 | 8.03 |
| 0.60 | 1.490 | 27.92 | 12.10 | 8.15 |
| 0.65 | 1.260 | 48.64 | 14.25 | 8.32 |
| 0.70 | 0.977 | 74.09 | 15.74 | 8.53 |

Across these four biases, gain keeps rising, but each step adds less (3.3, then 2.1, then 1.5 dB). Bandwidth rises modestly, and power increases almost sixfold. At 0.70 V bias the drain is still at 0.977 V, above the 0.25 V overdrive, so this sweep never reaches the point where the transistor leaves saturation.

![Amplifier gain for four gate biases](amplifier_gain.png)

## What I learned

A current mirror only copies its reference well if the output voltage stays close to the reference side's voltage. Adding a cascode made the copy almost independent of the output voltage, but it needed about four times more headroom, which is hard to find on a low-voltage supply. In the amplifier, more gain came from more current, so every extra decibel cost power. I also learned that "accurate" and "in saturation" are separate checks: the cascode current was already within 0.1% at 0.90 V, before the upper transistor reached its saturation boundary at 0.949 V.

## References

- ngspice User's Manual, available at [ngspice.sourceforge.io](https://ngspice.sourceforge.io/docs.html)
