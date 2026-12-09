# Session Handoff: Bus Pre-Trip Study Songs

## Goal
Turn the City of Calgary / CTA bus pre-trip inspection cheat sheets into catchy English study songs. **Every checklist point must be included.**

## Finished songs (Higgsfield media library)
| Song | Length | Link |
|---|---|---|
| Side Load Pre Trip, Dua Lipa-style disco-pop, female vocal (latest) | 5:14 | https://d2ol7oe51mr4n9.cloudfront.net/user_3CfVZSlyUoTnBBFOOa8JTQRJ8e6/13c4244b-3876-4204-a59a-c001e3ae3dff.mp3 |
| Side Load Pre Trip, pop-rap, tightened gaps | 5:05 | https://d2ol7oe51mr4n9.cloudfront.net/user_3CfVZSlyUoTnBBFOOa8JTQRJ8e6/91ffce8a-4750-4e6a-8cbb-e007264e750d.mp3 |
| Rear Load Bus, pop | ~10 min | https://d2ol7oe51mr4n9.cloudfront.net/user_3CfVZSlyUoTnBBFOOa8JTQRJ8e6/6bc1d93e-a4d9-4689-bd13-9b704d7f8362.mp3 |

Both side-load songs were transcribed and checked: all 8 sections and every point are present.

## Open items
1. **Downloadable file:** the user asked for a file they can download.
   - The host `d2ol7oe51mr4n9.cloudfront.net` is now allowed in the Default Cloud Environment.
   - The curl download into the workspace was still blocked by the automatic permission check.
   - Next step: once the user approves, download to `songs/` and send it with SendUserFile (display: attach).
2. **Optional style tweak:** offered to push the female version closer to "Levitating", "Don't Start Now" or "Houdini". No answer yet.
3. **Optional, not started:** the modern-style Rear Load parts were generated but never joined. The female disco-pop style could also be applied to Rear Load.

## How it was made (Higgsfield sandbox, `/home/user/fem` and `/home/user/side`)
- **Model:** `elevenlabs_music_v2_5`, at most 120 s per part. Generated as 4 parts per song.
- **Checking:** faster-whisper `small.en` with `condition_on_previous_text=False` gives word timestamps. `base.en` is unreliable on music.
- **Joining** (`fem/build.py`):
  - Cuts gaps longer than 1.5 s and crossfades the pieces.
  - Applies EQ +3 dB at 3 kHz and loudnorm to −14 LUFS.
- **Known issue:** ElevenLabs tends to skip "safety strap secure" and "manual operating bar". The fix was a separate short lift-verse clip spliced in.
- **Network:** the local container could not reach the Higgsfield CDN before the allowlist change, so all audio processing ran in the Higgsfield sandbox.

## Privacy
Never send the user's email address to external services.
