#!/usr/bin/env python3
"""Writes your Google sign-in client ID and secret into the Android and Windows config files
DURING THE BUILD, from GitHub secrets, so the secret never has to be stored in the repository.
Secrets needed (Settings > Secrets and variables > Actions): GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET."""
import json, os, sys
from xml.sax.saxutils import escape
cid = os.environ.get('GOOGLE_CLIENT_ID', '').strip()
sec = os.environ.get('GOOGLE_CLIENT_SECRET', '').strip()
if not cid or not sec:
    print('::error::GOOGLE_CLIENT_ID or GOOGLE_CLIENT_SECRET is missing. Add both under Settings > Secrets and variables > Actions.')
    sys.exit(1)
if not cid.endswith('.apps.googleusercontent.com') or ' ' in cid or ' ' in sec:
    print('::error::The Google client ID or secret looks wrong (the ID must end with .apps.googleusercontent.com and neither may contain spaces).')
    sys.exit(1)
os.makedirs('android/app/src/main/res/values', exist_ok=True)
open('android/app/src/main/res/values/google_oauth.xml', 'w', encoding='utf-8').write(
    '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
    f'    <string name="google_client_id" translatable="false">{escape(cid)}</string>\n'
    f'    <string name="google_client_secret" translatable="false">{escape(sec)}</string>\n</resources>\n')
json.dump({'clientId': cid, 'clientSecret': sec}, open('windows/google-config.json', 'w'), indent=2)
print('Google sign-in settings written (values are not shown).')
