# Concept CAD: 2A with soft edges

build123d source for the concept lean (2026-12-25, not final): folded ends, top back edge 59 mm, 1 in rounded top back edge, 1.5 mm fillets on every other crease (R-63), USB-C slot in a 2 mm plug pocket, centred on the back, with the reset pinhole beside it.

- `python3 make.py` writes `../out/vak_concept.step` (outer shape) and `../out/vak_dummy.step` / `.stl` (printable hand dummy, a fallback only: the plan builds the first clock with real parts and fits the steel last).
- Dummy: print standing on its base, 3 walls, 15 % infill, supports only under the start of the rocker. The pocket in the base takes eighteen 40 mm pieces of 3/4 in x 1/8 in steel flat bar (about 340 g), taped in. Total about 460 g with the centre of weight about 19.5 mm back and 33 mm up.
