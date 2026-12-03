---
name: seeing-transparency-estimate
description: "Estimates astronomical seeing and transparency for a coming night from the weather pattern, jet stream position, humidity and the look of the stars at dusk, and matches the conditions to suitable targets. Use when asked whether tonight is good for the Moon, double stars or faint galaxies, why stars are twinkling, or how to read an astronomy weather chart. Produces seeing and transparency ratings on simple scales, a short justification and suggested targets."
---

# Seeing and Transparency Estimate Skill

Two qualities of the night sky decide what is worth observing. Seeing is the steadiness of the air: good seeing holds stars still and reveals fine lunar detail and the belts of Jupiter. Transparency is the clarity of the air: good transparency lets faint galaxies show through. A night can be steady but hazy, or clear but turbulent, so the two are judged separately.

## Required Inputs

- Location and the night in question
- The weather pattern: high pressure, a passing front, a showery northerly and so on
- Jet stream position or high-altitude wind speeds, if available
- Humidity, dew point and any haze, dust or smoke
- Dusk observations: twinkling, sky colour near the horizon, stars visible in a familiar constellation

## Process

1. Judge transparency first. Fresh air behind a cold front gives excellent transparency. Humidity, haze under a stagnant high, Saharan dust or wildfire smoke reduce it. Count stars inside the Square of Pegasus to estimate the limiting magnitude.
2. Judge seeing next. A strong jet stream overhead almost always means poor seeing, however clear the sky. Settled high pressure with light winds at all levels often brings good seeing. Fierce twinkling high in the sky signals turbulence.
3. Watch for local heat: rooftops, chimneys, warm ground after a sunny day, and a telescope still cooling.
4. Rate seeing from 1 (boiling, stars smeared into blobs) to 5 (rock steady, diffraction rings still). Rate transparency from 1 (a handful of stars, milky sky) to 5 (Milky Way detail to the horizon).
5. Match targets. Good seeing suits the Moon, Jupiter, Saturn and close doubles. Good transparency suits galaxies, nebulae and wide-field sweeping. Poor in both suggests bright clusters, wide doubles or a night off.
6. Note likely changes: seeing often improves after midnight; transparency drops as dew forms.

## Output Structure

- Seeing rating with a one-line reason
- Transparency rating with a one-line reason
- Expected changes through the night
- Suggested targets for the conditions

## Common Mistakes

- Assuming a cloudless sky is good; the clearest nights just after a front are often turbulent.
- Judging seeing through a telescope that has not cooled.
- Rating transparency at the zenith when the targets lie low in the south.
- Ignoring the jet stream, the largest single cause of bad seeing.
- Writing off a hazy night that may give superbly steady views of the Moon.
