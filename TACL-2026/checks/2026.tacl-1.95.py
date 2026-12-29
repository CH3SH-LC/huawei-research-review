# 2026.tacl-1.95 | PDF pp. 9/10/11
# https://aclanthology.org/2026.tacl-1.95.pdf
if not __debug__: raise RuntimeError("Run without -O")
# Keys follow the numbered definitions in section 4.4, not the row positions.
settings={4:("no reasoning",True),5:("human",False),6:("human",True),7:("GPT-4o",True),8:("COMET-22",True)}
def holds_rl_changes_source(a,b):
    return settings[a][1]==settings[b][1] and settings[a][0]!=settings[b][0]
assert not holds_rl_changes_source(5,6)
assert holds_rl_changes_source(6,7)
full=[3.20,1.67,3.48,3.08,4.00]
without_human=[4.97,2.36,4.71,5.98,4.91]
gap=[round(x-y,2) for x,y in zip(without_human,full)]
print("setting 7 minus 6",gap)
assert gap==[1.77,.69,1.23,2.90,.91]
assert abs(1.62-full[1])>.01
assert 5.43!=8.27
# Table 4 omits the repeated English-Chinese pair in the second block.
metricx=[1.55,3.15,2.73,2.20,1.99,3.11,2.44,2.12,2.03]
xcomet=[.915,.902,.929,.944,.962,.847,.850,.838,.895]
assert round(sum(metricx)/9,2)==2.37 and round(sum(xcomet)/9,3)==.898
