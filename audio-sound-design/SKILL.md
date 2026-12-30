---
name: audio-sound-design
description: Sound design and audio production for video, animation and interactive experiences. Covers SFX, TTS, STT, procedural audio and deterministic finishing.
---

# Audio & Sound Design

## Sound effects

- bfxr2 / sfx-bfxr MCP: retro UI/game effects when the visual style fits.
- Freesound: use a configured MCP or API with FREESOUND_API_KEY supplied through local environment. Never put API keys in a skill, source file, public repo or log. Verify the specific asset license and attribution.
- Blender/procedural audio: generate motion-linked sound from animation data for drone, vehicle, machinery and kinetic scenes.
- Audacity and FFmpeg: free local tools for cleanup, edit, loudness and delivery.

## Text to speech

Prefer local/free options:
- Kokoro TTS: verify installation and available PT-BR voices.
- edge-tts: check current voice availability and terms.
- Web Speech API: browser narration when voice quality/browser support are acceptable.
- Connected providers only after model, cost and consent checks.

## Speech to text

- faster-whisper: local multilingual transcription; retain word timestamps where supported.
- Connected transcription only when local compute is insufficient; record provider and settings.

## Audio processing

FFmpeg for trim/resample/channel layout/normalize/mix/mux/metadata. librosa for BPM/onset/pitch/rhythm. pydub, soundfile and soxr for waveform processing. Reaper, Ardour or Audacity for full editing/mixing.

Resolve FFmpeg portably: command -v ffmpeg on Linux/macOS; where ffmpeg on Windows. Never hardcode machine-specific path.

## Workflows

- SFX: inspect visual timing -> find licensed sound -> trim/shape -> sync to frame -> mix -> audition.
- Narration: lock script -> record or local TTS -> word timing -> edit -> music/SFX -> loudness.
- Motion-linked sound: export position/velocity/acceleration/throttle events from 3D -> derive pitch/pan/gain/Doppler -> add ambience.
- Transcription: local faster-whisper -> validate names/numbers -> SRT/VTT -> captions.

## Delivery QA

Check integrated loudness, true peak, clipping, channel layout, sample rate, sync drift, dialogue intelligibility and fades. Listen to the complete final encode. A successful render job does not prove audio is correct.

## Security notice

A previous public revision of this skill contained a credential-like Freesound value. It is no longer present in the current file, but its value may remain in Git history and public clones. Rotate any active exposed key at its provider. Removing it from the current version does not revoke or erase it.
