# CDMX pixel-art banner

`cdmx-banner.gif` — 1320x468, 24 frames, 90 ms/frame, loops forever (~1.5 MB).

## The easter egg

The platform wall carries four real stations, each sitting under the landmark it
actually serves — **Revolución**, **Cuauhtémoc**, **Insurgentes** (the Ángel's own
station) and **Bellas Artes** — with a pictogram apiece in the Metro's house style
on a rosa-mexicano stripe.

At the far right, past the last station, there is a small bronze **dedication
plaque** reading `DAVID VIEYRA`. It is deliberately not a station sign: different
plate, different colour, no pictogram. You have to look for it.

Change the stations or the plaque text in `metro()`.

## Landmarks

| Landmark | Drawn as |
|---|---|
| Monumento a la Revolución | copper ribbed dome, bronze corner groups, deep arch |
| Catedral Metropolitana | twin belfries, Tolsá's tiled dome |
| Bandera Monumental | full ripple with shaded troughs |
| Torre Mayor · Torre Reforma · BBVA | rounded crown / tapered wedge with glazed slot / diagonal exoskeleton + garden floors |
| Torre Virreyes | faceted royal-blue crystal, undercut base |
| Estela de Luz | quartz lattice, panels lighting in sequence |
| **El Ángel de la Independencia** | column with entasis, Corinthian capital, bronze figures on the plinth |
| Arcos Bosques — "El Pantalón" | two legs under the lintel |
| Palacio de Bellas Artes | Talavera dome + two side domes, colonnade, roof sculpture |
| Torre Mitikah | oval envelope, notched crown — tallest in the scene |
| Torre Latinoamericana | podium, mullioned shaft, mirador, stepped crown, antenna |
| Museo Soumaya | asymmetric hourglass in hexagonal cladding |

Iztaccíhuatl and a smoking Popocatépetl on the horizon, three depth layers of
distant sprawl, and a smog inversion that thickens toward the ground.

## Regenerating it

    python3 -m pip install pillow
    python3 cdmx-banner.py

Drawn procedurally at 440x156 logical pixels, upscaled nearest-neighbour.

- `W`, `H`      canvas in logical pixels
- `SCALE`       3 -> 1320x468; 4 -> 1760x624 (~2 MB)
- `FRAMES`      animation length (24)
- `C`           the whole palette by name
- `FONT`        4x5 pixel font; `metro()` holds the station-name string
- `smoglayer()` y-range + two dither steps — raise for clean air, lower for contingencia
