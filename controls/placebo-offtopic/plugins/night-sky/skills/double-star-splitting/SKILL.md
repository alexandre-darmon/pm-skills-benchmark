---
name: double-star-splitting
description: "Works out whether a double star can be split with a given telescope by comparing its separation and brightness difference with the aperture's resolving limit, then sets out the magnification and conditions needed. Use when asked how to split a close pair, why a known double looks like a single star, or which doubles suit a small refractor. Produces a split verdict, a magnification ladder and notes on colour and companion position."
---

# Double Star Splitting Skill

Double stars are among the most rewarding targets for small telescopes. They shrug off light pollution, work under a bright Moon and show colours few other objects match. Whether a pair splits into two points depends on its separation, the brightness difference, the aperture and the steadiness of the air. This skill weighs those factors and says what to expect.

## Required Inputs

- The double star, such as Albireo, Epsilon Lyrae or Gamma Arietis
- Separation in arcseconds and the magnitudes of both stars, if known
- Telescope aperture and type, plus the eyepieces available
- Current seeing, or the general weather conditions

## Process

1. Find the resolving limit. The Dawes limit in arcseconds is roughly 116 divided by the aperture in millimetres: about 1.2 arcseconds for a 100 mm refractor and 0.6 for a 200 mm reflector.
2. Adjust for brightness difference. Dawes assumes two similar stars. A difference of two magnitudes needs roughly twice the separation; three or more can need several times the limit, as the companion hides in the primary's diffraction ring.
3. Adjust for seeing. Ordinary nights hold most telescopes to about 1.5 to 2 arcseconds, whatever their size.
4. Give a verdict: easy, achievable on a good night, very hard or beyond reach.
5. Build a magnification ladder. Start low to centre the pair, then step up. A pair needs at least 120 divided by its separation, in times magnification, to show two points; aim for one and a half to two times that. A 2-arcsecond pair needs about 60 times to show a gap and 100 times for a clean split.
6. Describe what to look for: the Airy discs, the dark gap, the direction of the companion and any colour contrast, such as the gold and blue of Albireo.
7. Suggest pairs of similar or slightly harder difficulty to try next.

## Output Structure

- Pair summary: name, separation, magnitudes and colours
- Resolving limit for the stated telescope and the adjusted verdict
- Magnification ladder with eyepieces matched to each step
- Viewing notes on the split and where the companion sits
- Two or three follow-on pairs

## Common Mistakes

- Applying the Dawes limit to very unequal pairs.
- Jumping to maximum magnification before the pair is centred.
- Trying hard pairs low in the sky, where the air is most turbulent.
- Judging a split before the optics reach outside temperature.
- Mistaking a diffraction ring for the companion; a real companion stays put when focus shifts.
