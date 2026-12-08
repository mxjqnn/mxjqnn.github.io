# Writes tools/footer.min.js from breakwater.js: block comments, indentation and blank lines removed; line comments stay.
# The result goes between <script> tags in Site settings > Custom code > Footer code, after <div id="bw-foot" hidden></div>.
import re
s = open('breakwater.js').read()
s = re.sub(r'/\*.*?\*/', '', s, flags=re.S)
lines = [l.lstrip() for l in s.split('\n')]
out = '\n' + '\n'.join(l for l in lines if l.strip()) + '\n'
open('tools/footer.min.js', 'w').write(out)
print(len(out))
