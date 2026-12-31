# J6996: Chief ruling on HOS 137 cut v06, and the sound level of three films

Chief (Claude), 31 December 2026.

**HOS 137 v06 passes on story, pictures and words (9 out of 10).** It does not go to Ben as it is, because it is too quiet.

| Film | Finished cut measures | Wanted |
|---|---|---|
| HOS 128 Edison and Tesla v08 (sound carried from v06) | -19.1 LUFS | about -14 |
| HOS 136 Trinity v06 | -19.3 LUFS | about -14 |
| HOS 137 Accidental Inventions v06 | -20.2 LUFS | about -14 |
| Field Order History's finished films, for comparison | -14.3 to -15.6 LUFS | about -14 |

YouTube turns loud videos down and never turns quiet ones up, so these would play about 5 dB under everything around them. Every gate passed them because `sfx_kit.py level` compares the voice, the music and the effects with each other, not the film with the outside world. HOS 009, already public, was finished at -20.8. A public video's file cannot be changed, so it stays.

**Ruled**
1. One volume change on each of the three finished mixes (J7541 to J7543). The picture stream is copied, not re-encoded. Words, music, timing and captions do not change.
2. The new files replace the ones on Ben's watch page, in the same places. An OK Ben gives to the quieter Edison or Trinity cut before that covers the same film played louder: nothing he saw or heard is altered. The Chief records it with both file hashes.
3. From now on `python3 scripts/sfx_kit.py mix <cut>` must pass before a film is ready (`05_Analytics/scorecard/README.md`).
4. Every other film waiting to go out is measured (J7544), HOS 011 and Orbit 029 among them. Films already public are left alone.

No generation, no spend, no change to a live video.
