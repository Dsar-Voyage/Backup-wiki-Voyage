"""Import Voyage release posts into data/changelog/<branch>.json (verbatim text, date, link to the original post).

Source: Voyage's release channels, followed (Discord "Follow") into a private server that the wiki owner controls,
read by a read-only bot through Discord's official API (GET /channels/{id}/messages). No user account is automated.

Private files, git-ignored, never printed:
  local/discord_bot_token          the bot token (one line)
  local/changelog_channels.json    {"channels": [{"id": "<mirror channel id>", "branch": "prod" | "beta" | "alpha" | "auto"}]}
"auto" assigns a post to alpha or beta when its first line names that branch, otherwise to prod.

Usage:
  fetch_changelog.py                       pull new and edited posts from every configured channel
  fetch_changelog.py --add BRANCH FILE --date YYYY-MM-DD [--url ORIGINAL_POST_URL]
                                           import one older post by hand (Follow only forwards new posts)
The output has no fetch timestamps, so an unchanged channel leaves the files byte-identical.
"""
import argparse
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from wiki_common import ROOT, BRANCHES, REPO_URL

API = 'https://discord.com/api/v10'
OUT = ROOT / 'data' / 'changelog'
LOCAL = ROOT / 'local'
USER_AGENT = 'DiscordBot (' + REPO_URL + ', 1.0)'  # Discord's required bot User-Agent form; no personal details
PAGE = 100
BACKFILL_LIMIT = 1000  # messages per channel on the first run


def load(branch):
    path = OUT / (branch + '.json')
    if path.exists():
        return json.loads(path.read_text(encoding='utf-8'))
    return {'branch': branch, 'entries': []}


def save(branch, data):
    OUT.mkdir(parents=True, exist_ok=True)
    data['entries'].sort(key=lambda e: (e['posted'], e['id']), reverse=True)
    with (OUT / (branch + '.json')).open('w', encoding='utf-8', newline='\n') as handle:
        handle.write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def request(path, token):
    req = urllib.request.Request(API + path, headers={'Authorization': 'Bot ' + token, 'User-Agent': USER_AGENT})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=30) as res:
                return json.loads(res.read().decode('utf-8'))
        except urllib.error.HTTPError as error:
            if error.code == 429:
                retry = json.loads(error.read().decode('utf-8') or '{}').get('retry_after', 2)
                time.sleep(float(retry) + 0.5)
                continue
            raise SystemExit('Discord API error %d on %s' % (error.code, path.split('?')[0].rsplit('/', 2)[-1]))
    raise SystemExit('Discord API kept rate-limiting; try again later')


def text_of(message):
    """The post's own text; embed-only announcements fall back to the embed title and description."""
    text = (message.get('content') or '').strip()
    if text:
        return text
    parts = []
    for embed in message.get('embeds') or []:
        if embed.get('title'):
            parts.append('## ' + embed['title'].strip())
        if embed.get('description'):
            parts.append(embed['description'].strip())
        for field in embed.get('fields') or []:
            parts.append('**' + field.get('name', '').strip() + '**\n' + field.get('value', '').strip())
    return '\n\n'.join(p for p in parts if p.strip())


def title_of(text):
    for line in text.splitlines():
        line = re.sub(r'^(?:#{1,6}|-#)\s+', '', line.strip())
        line = re.sub(r'[*_~`|]+', '', line).strip()
        line = re.sub(r'<a?:([A-Za-z0-9_]+):\d+>', '', line).strip()
        if line:
            return line[:140]
    return 'Release post'


def pick_branch(rule, text):
    if rule in BRANCHES:
        return rule
    head = title_of(text).lower()
    if re.search(r'\balpha\b', head):
        return 'alpha'
    if re.search(r'\bbeta\b', head):
        return 'beta'
    return 'prod'


def original_url(message):
    ref = message.get('message_reference') or {}
    if message.get('flags', 0) & 2 and ref.get('guild_id') and ref.get('channel_id') and ref.get('message_id'):
        return 'https://discord.com/channels/%s/%s/%s' % (ref['guild_id'], ref['channel_id'], ref['message_id'])
    return None  # not a followed (crossposted) message: never link into the private mirror server


def entry_for(message):
    text = text_of(message)
    if not text:
        return None
    ref = message.get('message_reference') or {}
    return {'id': ref.get('message_id') or message['id'], 'posted': message['timestamp'][:19] + 'Z',
            'edited': (message.get('edited_timestamp') or '')[:19] + ('Z' if message.get('edited_timestamp') else ''),
            'title': title_of(text), 'body': text, 'source_url': original_url(message),
            'source_name': re.sub(r'\s*#.*$', '', (message.get('author') or {}).get('username', 'Voyage')) or 'Voyage'}


def pull():
    token_file, config_file = LOCAL / 'discord_bot_token', LOCAL / 'changelog_channels.json'
    if not token_file.exists() or not config_file.exists():
        print('changelog: not configured (local/discord_bot_token and local/changelog_channels.json); skipped')
        return 0
    token = token_file.read_text(encoding='utf-8').strip()
    channels = json.loads(config_file.read_text(encoding='utf-8'))['channels']
    books = {b: load(b) for b in BRANCHES}
    known = {e['id']: (b, e) for b, book in books.items() for e in book['entries']}
    added = updated = 0
    for channel in channels:
        messages, before = [], None
        while len(messages) < BACKFILL_LIMIT:
            batch = request('/channels/%s/messages?limit=%d%s' % (channel['id'], PAGE, '&before=' + before if before else ''), token)
            if not batch:
                break
            messages += batch
            # Stop paging once a page reaches posts already imported (edits of recent posts are still re-read).
            if any((m.get('message_reference') or {}).get('message_id', m['id']) in known for m in batch):
                break
            before = batch[-1]['id']
        for message in messages:
            entry = entry_for(message)
            if not entry:
                continue
            if entry['id'] in known:
                branch, old = known[entry['id']]
                if old.get('manual'):
                    continue
                if (old['body'], old.get('edited')) != (entry['body'], entry['edited']):
                    old.update(entry)
                    updated += 1
                continue
            branch = pick_branch(channel.get('branch', 'auto'), entry['body'])
            books[branch]['entries'].append(entry)
            known[entry['id']] = (branch, entry)
            added += 1
    for b, book in books.items():
        save(b, book)
    print('changelog: %d new, %d edited posts' % (added, updated))
    return 0


def add(branch, file, date, url):
    if branch not in BRANCHES:
        raise SystemExit('branch must be one of ' + ', '.join(BRANCHES))
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', date):
        raise SystemExit('--date must be YYYY-MM-DD')
    if url and not re.fullmatch(r'https://discord\.com/channels/\d+/\d+/\d+', url):
        raise SystemExit('--url must be a discord.com/channels/... message link')
    text = Path(file).read_text(encoding='utf-8').strip()
    book = load(branch)
    ident = 'manual-' + hashlib.sha256((date + text).encode('utf-8')).hexdigest()[:12]
    if any(e['id'] == ident for e in book['entries']):
        print('already imported')
        return 0
    book['entries'].append({'id': ident, 'posted': date + 'T00:00:00Z', 'edited': '', 'title': title_of(text), 'body': text,
                            'source_url': url, 'source_name': 'Voyage', 'manual': True})
    save(branch, book)
    print('imported 1 post into', branch)
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--add', nargs=2, metavar=('BRANCH', 'FILE'))
    parser.add_argument('--date')
    parser.add_argument('--url')
    args = parser.parse_args()
    if args.add:
        if not args.date:
            parser.error('--add needs --date')
        return add(args.add[0], args.add[1], args.date, args.url)
    return pull()


if __name__ == '__main__':
    sys.exit(main())
