# Huss opener quality comparison

**Task.** Compare the first passage of @larpniverse’s November 13 *While they are out partying* video with Cutroom’s second *Cone Flipper* cut. Test a closer opener on the existing local Blender 5.3.0 build. The 75.306-second reference was retrieved from a mirror using the confirmed original post ID, 7707635922652630285. The source streams were 576×1024 H.264 at 30 fps with AAC. [Original TikTok](https://www.tiktok.com/@larpniverse/video/7707635922652630285)

| Measure | November 13 reference | Cone Flipper v2 |
| --- | --- | --- |
| First spoken hook | Nine words in about 2.1 s | Eight words over a 3.15 s clip |
| First chant | About 2.16 s | About 6.27 s by isolated WAV onset |
| First chant pattern | Two groups of three in about 1.9 s | One group of three in about 1.1 s |
| Opening eight seconds, integrated loudness | −15.6 LUFS | −16.3 LUFS |
| Opening eight seconds, loudness range | 3.7 LU | 1.3 LU |
| Approximate median pitch of voiced frames in the first hook | 175 Hz | 117 Hz |
| Approximate median pitch of voiced frames in the first chant passage | 282 Hz | 158 Hz |

Breath times in the reference come from Parakeet timestamps cross-checked against the chopped passage. Pilot timing comes from the isolated Kokoro WAV. The pitch figures are autocorrelation estimates from the published mixes. Music, room sound, and effects may bias individual frames. Direct auditory playback was unavailable to the agent.

**Picture.** The reference uses a neighborhood wide, ground-level practice shots, faces filling the frame, shadows that anchor feet and props, and single words near the center. The Pillow pilot favors broad static staging, flat unlit geometry and a nearly constant lower caption line. Render size alone did not account for the quality difference.

**Test.** Rebuilt the cone-opening passage in Blender using a jointed character, beveled geometry, warm porch lights against cool exterior fill, 3D shadows, and three camera setups. Shortened the voice from 3.15 s to about 2.20 s. Timed six new exhale transients in two groups, combined processed local speech with filtered breath noise, and removed the synthesized music bed. This is an original performance test with six cone actions and center-positioned word captions. The delivered chant uses processed Kokoro. A separate stressed-phoneme audition moved its measured pitch farther from the reference. The selected opener measures about 168 Hz in the narration and 198 Hz in the chant. Parakeet detects the rapid hits but misidentifies their words. The sound still needs a human performance check. Output uses 15 individually rendered animation frames per second in a 30 fps delivery stream.

**Decision.** Keep Blender available for lit and articulated scenes. The test is limited to a short opener. The complete episode still uses the previous renderer and narration. Favor performed breaths for a full quality pass.

Evidence and source scripts are in `runs/tool-evals/2026-12-02-huss-opener/`. The reference and measurements are in `runs/huss-town/reference-audit/`. The reference is for analysis, and its audio and picture are absent from the opener export.

## R6-style revision after feedback

Roblox’s legacy R6 rig has six body parts and five poseable joints. Classic clothing appears as image textures on the avatar. The Blender revision keeps that visual grammar with straight cuboid torso and limbs, a short cylindrical head, a face close to the head surface, and printed clothing details. It uses original geometry and a teal track top with a rust cap. It is a Blender scene using R6 proportions, without a Roblox Studio runtime test. [Roblox Rig Generator](https://create.roblox.com/docs/studio/rig-builder) · [Classic clothing documentation](https://create.roblox.com/docs/characters/appearance)

Tested two CC0 human exertion recordings. The BaggoNotes recording provided voiced attacks and separate noisy tails. The other take was predominantly short and voiced. The final mix uses only BaggoNotes for the six chant hits with separate edits for each onset and softer, fricative third hits. A newly cast Kokoro voice handles the spoken hook. It still needs human playback review. The side-by-side listening test uses an identical R6 picture stream and substitutes the previous synthesized track. [Selected recording](https://freesound.org/people/BaggoNotes/sounds/718967/) · [Alternate recording](https://freesound.org/people/ale-batec/sounds/511023/)

Evidence and all stages are in `runs/tool-evals/2026-12-02-huss-r6/`. See `r6-opener.mp4`, `same-picture-old-audio.mp4`, `contact.png`, and `verify.json`.

## Original chant timing

The original November 13 audio has voiced attacks at roughly 2.24, 2.45 and 2.65 seconds. The complete pattern repeats 0.968 seconds later. After high-pass filtering, normalized waveform correlation was approximately 0.96 between the two triplets. The earlier R6 test used separate takes at approximately 0.29-second spacing and faded the third hit. In the original, the third hit still begins with a strong voiced pulse.

The same R6 picture was retimed against those six onsets and exported with two audio tracks for direct comparison. The private reference edit uses only the 1.626-second creator audio excerpt from 2.214 to 3.840, with boundary fades. The independent version combines recorded voiced attacks with separate fricative tails and repeats the entire three-hit performance. Both files decode fully and contain identical picture streams. The independent version has not been checked by ear. [Creator source](https://www.tiktok.com/@larpniverse/video/7707635922652630285) · [Independent breath recording](https://freesound.org/people/BaggoNotes/sounds/718967/)

Evidence is in `runs/tool-evals/2026-12-02-huss-original-sound/`.
