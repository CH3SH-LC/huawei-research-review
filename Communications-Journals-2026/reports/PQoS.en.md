[Index](../index.en.md) · [中文](PQoS.zh.md) · Tier 2

# Figure 6 labels test-time noise while the discussion describes noise during training

**6G-Enabled Cooperative Connected and Automated Mobility: Are We There Yet?**

Mate Boban, Alessandro Bazzi, Claudia Campolo, Alexey Vinel, Mario Castaneda, Luca de Nardis, Eirini Liotou, Jérôme Härri, Nikolaos Koursioumpas, Lina Magoula, Barbara Masini, Antonella Molinaro, Lei Wan, Tommaso Zugno

[IEEE OJ-ITS 7 (2026)](https://doi.org/10.1109/ojits.2026.3749067) · [Full text](../papers/PQoS.pdf) · [Source PDF](https://publikationen.bibliothek.kit.edu/1000199263/196727130) · [Python](../checks/PQoS.py)

## Affiliation and source

Affiliation 1 lists Mate Boban, Mario Castaneda and Tommaso Zugno at the Munich Research Center of Huawei Technologies Duesseldorf GmbH. This IEEE copy is hosted by KIT.

## Where to look

The horizontal axis in Figure 6 on PDF page 17 specifies noise introduced in SINR during testing. The bottom right of that page and top left of page 18 discuss the training signal and report error below 2% for noise below 3 dB.

## Calculation

Even if the text is read as referring to testing, the blue curve crosses 2% before 3 dB. In the embedded 642 by 482 image, count pixels from zero at the upper left. The horizontal endpoints 0 and 10 are near columns 92 and 601. At column 232, about 2.75 dB, the curve is near row 241. Linear calibration against the 0.4 and 1.2 Mbps reference lines at rows 388.5 and 127.5 gives about 0.85 Mbps. This exceeds 2% of 40 Mbps, or 0.8 Mbps. At zero noise the same calibration yields about 0.35 Mbps against 0.38 Mbps in the text.

## Implications and limits

These are graphical estimates. Both zero-noise values remain below 1%. Figure 6 cannot by itself establish the effects of adding noise during training. This review concerns the labels and plotted threshold, leaving model performance open.

## Page excerpts

[p. 1](../papers/PQoS.pdf#page=1)

![p. 1](../evidence/PQoS-1-p1.png)

[p. 17](../papers/PQoS.pdf#page=17)

![p. 17](../evidence/PQoS-2-p17.png)

[p. 17](../papers/PQoS.pdf#page=17)

![p. 17](../evidence/PQoS-3-p17.png)

[p. 18](../papers/PQoS.pdf#page=18)

![p. 18](../evidence/PQoS-4-p18.png)

SHA-256 · `0cd1f09d84ca91b9c520fd2b5773ac34e9139f654bcc82e49d9fa983a8b68f89`
