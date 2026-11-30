# Minifies breakwater.css into tools/styles.min.css and webflow-2-styles-embed.html
import re
s=open('breakwater.css').read()
s=re.sub(r'/\*.*?\*/','',s,flags=re.S)
s=re.sub(r'\s+',' ',s)
for ch in ['{','}',';',',','>']: s=re.sub(r'\s*'+re.escape(ch)+r'\s*',ch,s)
s=re.sub(r':\s+',':',s)
s=s.replace(';}','}').strip()
open('tools/styles.min.css','w').write(s)
# Webflow allows 50,000 characters per Code Embed, so the sheet is split at rule boundaries; the embeds sit back to back.
# Part C is the "Later fixes" section at the end of breakwater.css: small, so it can be re-pasted without touching A and B.
cut=s.index('.wwa-hero{--up')   # fixed split point so a change in one half leaves the other untouched
cut2=s.rindex('@media',0,s.index('.why .big{margin-top'))
open('tools/styles-a.min.css','w').write(s[:cut]); open('tools/styles-b.min.css','w').write(s[cut:cut2]); open('tools/styles-c.min.css','w').write(s[cut2:])
print('part A',cut,'part B',cut2-cut,'part C',len(s)-cut2)
open('webflow-2-styles-embed.html','w').write('<!-- Breakwater styles: paste into THREE Code Embeds placed first on the page (Webflow caps an embed at 50,000 characters). Embed 1: -->\n<style>\n'+s[:cut]+'\n</style>\n<!-- Embed 2, directly after embed 1: -->\n<style>\n'+s[cut:cut2]+'\n</style>\n<!-- Embed 3 (later fixes), directly after embed 2 and before the tokens embed: -->\n<style>\n'+s[cut2:]+'\n</style>\n')
print(len(s))
