import os, glob, re, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'wiki'))
issues = []
for f in sorted(glob.glob('*.md')):
    data = open(f, 'rb').read()
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError as e:
        issues.append((f, 'DECODE_ERROR: %s' % e))
        continue
    n_fffd = text.count('�')
    if n_fffd:
        issues.append((f, 'U+FFFD x%d' % n_fffd))
    hw = re.findall(u'[･-ﾟ]', text)
    if hw:
        issues.append((f, 'halfwidth-katakana x%d' % len(hw)))
    c1 = re.findall(u'[-]', text)
    if c1:
        issues.append((f, 'C1-control x%d' % len(c1)))
    try:
        text.encode('utf-8')
    except UnicodeEncodeError as e:
        issues.append((f, 'SURROGATE: %s' % e))
if issues:
    for f, msg in issues:
        print(f, msg)
    sys.exit(1)
else:
    print('PASS: 无编码错误')
