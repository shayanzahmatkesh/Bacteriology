"""Merge researched video additions without losing the original chapter library."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    path = ROOT / 'content/youtube_videos.json'
    current = json.loads(path.read_text(encoding='utf-8'))
    candidates = json.loads((ROOT / 'python/_new_youtube_candidates.json').read_text(encoding='utf-8'))
    for module in sorted((ROOT / 'js/modules').glob('mod*.js')):
        match = re.search(r'push\((\{[\s\S]*\})\);?\s*$', module.read_text(encoding='utf-8').strip())
        data = json.loads(match.group(1))
        key = str(data['number'])
        original = data.get('youtubeVideos', [])
        merged = {video['id']: video for video in original}
        merged.update({video['id']: video for video in current.get(key, [])})
        for candidate in candidates.get(key, []):
            if candidate['id'] not in merged:
                merged[candidate['id']] = {
                    'id': candidate['id'], 'titleEn': candidate['title'],
                    'author': candidate['author'], 'duration': candidate.get('length', ''),
                    'thumb': f"https://i.ytimg.com/vi/{candidate['id']}/hqdefault.jpg",
                }
        prefix = original[0]['titleFa'].split('—')[0].strip() if original else data['titleFa']
        videos = list(merged.values())
        for index, video in enumerate(videos, 1):
            video['titleFa'] = f'{prefix} — ویدیو {index}'
            if not video.get('descFa') or video['descFa'].startswith('مرور تصویری مبحث'):
                video['descFa'] = f"آموزش تکمیلی {prefix}؛ ارائه از کانال {video['author']}"
        current[key] = videos
    path.write_text(json.dumps(current, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Chapter media merged:', len(current), 'chapters;', sum(map(len, current.values())), 'videos')


if __name__ == '__main__':
    main()
