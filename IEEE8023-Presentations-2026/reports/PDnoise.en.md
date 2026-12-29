# The full SNR denominator on page 3 adds watts squared to amperes squared

[Index](../index.en.md) · [中文](PDnoise.zh.md) · [Python](../checks/PDnoise.py) · [Index extract](../evidence/PDnoise/agenda.json)

**Proposed Baseline for 400GPL 500m objectives**  
Xiaojie Fan, Ping Liao, Yu Xu · Huawei Technologies  
P802.3dv · November 2026 plenary · 10 Nov 2026 (index) · II

The table defines detector noise σ_PD in W. The full receiver SNR denominator adds σ_PD² directly, giving W² alongside two terms in A². The numerator also has units of A².

## Verification

Responsivity R is in A/W. Both received power P_s and transmitter noise σ_tx,n are in W, so (R P_s)² and (R σ_tx,n)² are in A². IRN is in A/√Hz and BW in Hz, giving (IRN √BW)² in A². An equivalent detector noise current would require A in the table. A quantity in W needs an explicit conversion to current. The script checks the unit exponents using a manual transcription of the displayed formula.

## Scope

The reduced expression drops both detector and transmitter noise. Applying 20 log₁₀(IRN multiplier × √BW multiplier / R multiplier) to page 4 reproduces 2.5, 3.5, 3.0 and 9.0 dB. The inconsistency affects the full equation and its definitions. It does not invalidate the subsequent budget.

## Versions and sources

**fan_x_3dv_01a_2611.pdf **

[PDF](../papers/PDnoise.pdf) · [p. 1](../papers/PDnoise.pdf#page=1) · [p. 3](../papers/PDnoise.pdf#page=3) · [p. 4](../papers/PDnoise.pdf#page=4) · [IEEE 802.3](https://www.ieee802.org/3/dv/public/2611/index.html) · [IEEE PDF](https://www.ieee802.org/3/dv/public/2611/fan_x_3dv_01a_2611.pdf)

SHA-256 `12b2042afdb7246f38a264809411b842d49ac7826f7aaac2e5624b0dbc29866d`

## Source pages

[PDnoise.pdf · p. 1](../papers/PDnoise.pdf#page=1)

![PDnoise.pdf · p. 1](../evidence/PDnoise/PDnoise-p1.png)

[PDnoise.pdf · p. 3](../papers/PDnoise.pdf#page=3)

![PDnoise.pdf · p. 3](../evidence/PDnoise/PDnoise-p3.png)

[PDnoise.pdf · p. 4](../papers/PDnoise.pdf#page=4)

![PDnoise.pdf · p. 4](../evidence/PDnoise/PDnoise-p4.png)
