[Index](../index.en.md) · [中文](F5G.zh.md) · Tier 3

# Figure 6 labels packets per second on its axis and packets per minute in its caption

**A Real-Time Energy-Efficient Monitoring and Management Framework for Sustainability of F5G-Advanced Networks**

Waleed Akbar, Francisco Javier Vilchez, Pablo Armingol Robles, Lluis Gifre, Ricard Vilalta, Óscar González de Dios, Juan Pedro Fernández-Palacios, Yi Lin, Liang Zhang, Raül Muñoz

[IEEE Communications Magazine 64(3), March 2026 · author copy](https://doi.org/10.1109/mcom.001.2500288) · [Full text](../papers/F5G.pdf) · [Source PDF](https://zenodo.org/records/18933750/files/A%20Real-Time%20Energy-Efficient%20Monitoring%20and%20Management%20Framework%20for%20Sustainability%20of%20F5G-Advanced%20Networks.pdf) · [Python](../checks/F5G.py)

## Affiliation and source

The Zenodo manuscript lists Yi Lin and Liang Zhang at Huawei Technologies, Paris. The publication DOI identifies the article. The journal typesetting has not been checked for these labels.

## Where to look

On PDF page 6 the axes and legends of Figure 6(a–b) use Pkt/s. The caption and the lower left column describe packets per minute. The horizontal axis also mentions a one-minute averaging interval.

## Calculation

The same number interpreted as a per-second rate or a per-minute count differs by a factor of 60 after unit conversion. For example, 0.95×10⁶ packets per second gives about 57 million packets in one minute. A count of 950000 in a minute corresponds to only about 15833 packets per second.

## Implications and limits

A one-minute average of per-second rates retains units of packets per second. The averaging window could explain the reference to minutes but does not reconcile the units as written. This label discrepancy cannot identify the counter configuration or establish an error in energy savings.

## Page excerpts

[p. 1](../papers/F5G.pdf#page=1)

![p. 1](../evidence/F5G-1-p1.png)

[p. 6](../papers/F5G.pdf#page=6)

![p. 6](../evidence/F5G-2-p6.png)

[p. 6](../papers/F5G.pdf#page=6)

![p. 6](../evidence/F5G-3-p6.png)

SHA-256 · `1af35ecdf7b3846755dda226a14c5d8d13ece316e846ff077b622bd5aff71047`
