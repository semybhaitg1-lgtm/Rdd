"""Reported match-login profiles based on lobe's declared profiles.

These are unverified reported values, not full fingerprints or real devices.
Memory and other fields not supplied by the source remain at existing defaults.
"""
# This is a reported protocol field, not the machine's network address.
DEFAULT_REPORTED_IP = '27.61.46.111'

PROFILES = {
    'lobe-v2312': {
        'os': 'Android OS 13 / API-33', 'model': 'V2312', 'gpu': 'Mali-G57',
        'resolution': (2400, 1080), 'dpi': '440',
        'cpu': 'ARM64 FP ASIMD AES | 2400 | 8', 'renderer': 'OpenGL ES 3.2',
    },
    'lobe-pixel-7a': {
        'os': 'Android OS 14 / API-34', 'model': 'Google Pixel 7a',
        'gpu': 'Mali-G710', 'resolution': (2400, 1080), 'dpi': '420',
        'cpu': 'ARM64 FP ASIMD AES | 2850 | 8', 'renderer': 'OpenGL ES 3.2',
    },
    'lobe-oneplus-11r': {
        'os': 'Android OS 13 / API-33', 'model': 'OnePlus 11R',
        'gpu': 'Adreno (TM) 730', 'resolution': (2412, 1080), 'dpi': '450',
        'cpu': 'ARM64 FP ASIMD AES | 3200 | 8', 'renderer': 'OpenGL ES 3.2',
    },
    'lobe-samsung-s23': {
        'os': 'Android OS 13 / API-33', 'model': 'Samsung SM-S911B',
        'gpu': 'Adreno (TM) 740', 'resolution': (2340, 1080), 'dpi': '425',
        'cpu': 'ARM64 FP ASIMD AES | 3200 | 8', 'renderer': 'OpenGL ES 3.2',
    },
}