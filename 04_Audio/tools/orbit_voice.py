#!/usr/bin/env python3
"""Locked Orbit channel voice — British Ben Orbit Narrator (IVC).

Import these constants in every VO generator. Do not swap voice_id without an
explicit channel-voice change request.
"""
from __future__ import annotations

VOICE_NAME = "Ben Orbit Narrator"
VOICE_ID = "kDch6ACCIpqgQ0NsU9kk"
VOICE_ACCENT = "British (Ben IVC)"
MODEL_ID = "eleven_v3"

# Production lock (V003 / V004)
LEGACY_VOICE_SETTINGS = {
    "stability": 0.34,
    "similarity_boost": 0.78,
    "style": 0.42,
    "speed": 1.04,
    "use_speaker_boost": True,
}
# Existing generators and pickups retain their historical pace.
VOICE_SETTINGS = LEGACY_VOICE_SETTINGS
# Ben, 11 Dec 2026 (J5550): Orbit A; HOS and Field Order History D.
NATURAL_VOICE_SETTINGS = {**LEGACY_VOICE_SETTINGS, "stability": 0.5, "style": 0.30, "speed": 0.98}
STORYTELLER_VOICE_SETTINGS = {**LEGACY_VOICE_SETTINGS, "stability": 0.0, "style": 0.55, "speed": 1.00}
CHANNEL_LONG_SETTINGS = {"owb": STORYTELLER_VOICE_SETTINGS, "ww2": NATURAL_VOICE_SETTINGS,
                         "hos": NATURAL_VOICE_SETTINGS}

LONG_VOICE_SETTINGS = CHANNEL_LONG_SETTINGS["owb"]


# Eleven v3 discrete TTD stability modes: 0.0 (Creative), 0.5 (Natural), 1.0 (Robust).
# Non-discrete values (e.g. 0.34) are snapped by the API; style/speaker_boost are
# reported as unsupported on eleven_v3 by /v1/models. Always record applied settings
# from /v1/history/<history_item_id> alongside the settings sent.
V3_STABILITY_VALUES = (0.0, 0.5, 1.0)
V3_AUDIO_TAGS = (
    "[curious]",
    "[thoughtful]",
    "[quietly]",
    "[warmly]",
    "[serious]",
    "[short pause]",
)

# Sampler presets for voice tests (vo_take.py --sample <preset>).
# VOICE_ID and MODEL_ID stay locked; production VOICE_SETTINGS above is unchanged.
SAMPLE_PRESETS = {
    "control": {
        "label": "Control (current production lock)",
        "settings": dict(VOICE_SETTINGS),
        "allows_tags": False,
    },
    "storyteller": {
        "label": "Storyteller (v3 Creative stability 0.0, style 0.55, speed 1.00, v3 tags)",
        "settings": {
            "stability": 0.0,
            "similarity_boost": VOICE_SETTINGS["similarity_boost"],
            "style": 0.55,
            "speed": 1.00,
            "use_speaker_boost": VOICE_SETTINGS["use_speaker_boost"],
        },
        "allows_tags": True,
    },
    "natural": {
        "label": "Natural (v3 Natural stability 0.5, style 0.30, speed 0.98)",
        "settings": {
            "stability": 0.5,
            "similarity_boost": VOICE_SETTINGS["similarity_boost"],
            "style": 0.30,
            "speed": 0.98,
            "use_speaker_boost": VOICE_SETTINGS["use_speaker_boost"],
        },
        "allows_tags": False,
    },
    "warm_slower": {
        "label": "Warm and slower (v3 Natural stability 0.5, style 0.30, speed 0.95)",
        "settings": {
            "stability": 0.5,
            "similarity_boost": VOICE_SETTINGS["similarity_boost"],
            "style": 0.30,
            "speed": 0.95,
            "use_speaker_boost": VOICE_SETTINGS["use_speaker_boost"],
        },
        "allows_tags": False,
    },
}

DESCRIPTION = (
    "Warm, articulate British educational narrator with calm authority, "
    "cinematic curiosity and restrained mystery. Quietly dramatic — never "
    "theatrical, never trailer-like."
)

# Append to every Gemini Veo / Seedance prompt (never ElevenLabs Image & Video for new CG).
# Video models often invent American narration — never use that audio.
# Channel VO = ElevenLabs Ben Orbit Narrator only (VOICE_ID above).
CG_SILENT_AUDIO_BLOCK = (
    "SILENT PICTURE ONLY: no dialogue, no narration, no voiceover, no spoken "
    "words, no lip sync speech, no American or any-language talking. No announcer. "
    "Mute or ambient space soundscape only if the model requires an audio track. "
    "Channel voiceover is added later in edit (British Ben Orbit Narrator)."
)

CG_PREFACE = (
    "Premium cinematic 3D animation, educational space documentary. Soft warm "
    "key light on Orbit, cool scientific accents, shallow depth of field, "
    "continuous subtle hover. Full character motion — not a still with light "
    "wiggle. " + CG_SILENT_AUDIO_BLOCK + " "
)
