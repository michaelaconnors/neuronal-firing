from pathlib import Path
p = Path('index.qmd')
s = p.read_text()
old = 'model/neuronal-firing-v8.js'
new = 'model/neuronal-firing-v9.js'
if old not in s and new not in s:
    raise SystemExit('Expected Version 8 or 9 script reference not found; no changes made.')
s = s.replace(old, new)
s = s.replace('brief-pulse threshold current, four ramp measurements and the missing-ramp indicator remain fixed at their default values.', 'brief-pulse threshold current, brief-pulse fast trough voltage, four ramp measurements and the missing-ramp indicator remain fixed at their measured or preprocessed default values.')
s = s.replace('decorative spike peaks and troughs within the fixed 2 ms refractory interval.', 'illustrative spike peaks and an illustrative 5 mV dip below rest within the fixed 2 ms refractory interval.')
s = s.replace('Peak and trough shape does not change the LIF calculation.', 'The illustrative spike shape, including the 5 mV dip below rest, does not change the LIF calculation. Neither model predicts the magnitude of this dip.')
p.write_text(s)
print('Homepage updated; other content and navigation preserved.')
