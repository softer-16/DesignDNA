from pathlib import Path
import json, re
root = Path(__file__).resolve().parents[1]
required = ['SKILL.md','README.md','references/PERSONAL_AESTHETICS.md','references/feedback-log.md','references/ui-design.md','references/personal-brand.md','references/presentation.md','references/scientific-figures.md','references/poster-design.md','references/anti-patterns.md','references/quality-checklist.md','references/reference-index.md','assets/palettes.json','assets/design-tokens.css']
for name in required:
    assert (root/name).is_file() and (root/name).stat().st_size, name
skill = (root/'SKILL.md').read_text(encoding='utf-8')
assert skill.startswith('---\nname: personal-design\ndescription:')
for name in re.findall(r'`((?:references|assets)/[^`]+)`', skill):
    assert (root/name).is_file(), name
def luminance(color):
    channels = [int(color[i:i+2],16)/255 for i in (1,3,5)]
    linear = [c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in channels]
    return sum(c*w for c,w in zip(linear,(.2126,.7152,.0722)))
palettes = json.loads((root/'assets/palettes.json').read_text(encoding='utf-8'))['palettes']
assert len({p['id'] for p in palettes}) == len(palettes)
for p in palettes:
    for c in p['colors'].values():
        assert re.fullmatch(r'#[0-9A-Fa-f]{6}',c), c
    for key, entry in p['readable_foregrounds'].items():
        assert re.fullmatch(r'#[0-9A-Fa-f]{6}',entry['foreground'])
        a,b = sorted([luminance(p['colors'][key]),luminance(entry['foreground'])])
        ratio = (b+.05)/(a+.05)
        assert ratio >= 4.5 and abs(round(ratio,2)-entry['contrast']) <= .01, (p['id'],key)
print('PASS: required text files, Skill references, palette values and contrast.')
for name in ('assets/reading-sharing-rose-preview.png','../docs/index.html'):
    if not (root/name).is_file():
        print('PENDING: original release asset',name)
