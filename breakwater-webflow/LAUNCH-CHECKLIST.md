# Breakwater: launch checklist

Written 19 October 2026 from a pass over staging (behind the site password) with Lighthouse 12 and a page-by-page crawl. Re-checked on 4 November 2026 against staging, the Webflow page settings and the build sheet, and kept up to date since (last on 8 December 2026): ticked items are done, and each open item says what is still missing. Tick things off here as they are done.

**Live since 8 December 2026.** Max switched the site password off and published to the custom domain at 09:50 UTC (4:50 a.m. Eastern). The site answers at **https://breakwaterinitiative.org**; `www` and plain `http` redirect to it. Checked minutes later: all thirteen pages in the sitemap return 200 with the current script and styles, missing addresses return the 404 page, no page mentions the staging address, and the certificate is valid to 7 March 2027. Staging (`breakwater-initiative-website.webflow.io`) is open as well, since the password is one setting for every domain, and its robots.txt keeps search engines out. What is still open is marked below; the short list is the launch essay (a draft), analytics and Search Console, and a test of the two forms from the live address.

## Speed checks

The password is off since 8 December, so Google PageSpeed Insights now works on the live address (https://pagespeed.web.dev) and Lighthouse needs no cookie. The 8 December numbers on the live domain are in section 5. Until then the password page stopped PageSpeed Insights (staging returned 401 to it), and these were the three ways to measure:

1. **Lighthouse in Chrome DevTools** (day to day). Open staging in Chrome, enter the password once, then DevTools > Lighthouse > Analyze. It uses your logged-in session. Test in an incognito window so extensions do not skew it, and run both Mobile and Desktop.
2. **Lighthouse from the terminal** (what the numbers below come from). `tools/cdp.py` can hand over the gate cookie; the command is `npx lighthouse@12 <url> --extra-headers='{"Cookie":"wf_auth=..."}'`. Ask Claude to rerun it after changes.
3. **PageSpeed Insights proper** once, just before launch: switch the password off in Site settings, publish, run PSI on the staging URL, then switch it back on and publish again. PSI's "field data" will stay empty until the live domain has had real visitors for about a month, so the lab numbers are the ones to read.

Baseline on 19 October (home page):

| | Mobile | Desktop |
|---|---|---|
| Performance | 72 | 84 |
| Largest Contentful Paint | 5.5 s | 2.0 s |
| First Contentful Paint | 2.6 s | 1.0 s |
| Cumulative Layout Shift | 0 | 0 |
| Total Blocking Time | 20 ms | 0 ms |
| Accessibility / Best practices | 100 / 100 | 100 / 100 |
| SEO | 58 | 58 |

The SEO score was low only because of the password (not crawlable) and missing meta descriptions; both are dealt with.

## How to use this list

Phases run roughly in order. Each line says who can do it: **C** the connector from this repo, **D** the Webflow Designer or dashboard (Max), **B** Breakwater (content, accounts, legal). Findings from the 19 October pass are folded in where they belong; the 4 November re-check is noted in italics.

## 1. Content and copy (B, with D for entry)

- [x] Placeholder copy replaced. *The 4 November crawl finds no "placeholder" text on any page; the final copy went in on 2 and 3 November.*
- [ ] Launch essay published. *The final text went into the draft post on 8 December from the Substack preview (title, slug, excerpt, author, date, body with 25 footnotes; see BUILD-SHEET.md). It is still a draft and not on the live site, staging or anywhere public (its address returns the 404 page on both): the essay is embargoed until 6:00 a.m. Eastern on 8 December. To publish: open the item in the CMS, check it, and publish it (or set it to "Ready" and publish the site). Open before then: one article title in the body had a placeholder link in the source and is plain text until Breakwater send the address; no featured image is set (Ideas posts do not use one); the closing quote is set as text, where Substack shows a quote-card image. After the embargo, the working files in `assets/posts/` can be committed.*
- [ ] People collection complete. *The core team is ten people, the fellows eleven (five of them senior fellows) and the advisors fourteen (Roy Bahat's entry, a draft on the evening of 7 December, was published again by Max on 8 December; all fourteen show on staging). On 8 December the advisors' and fellows' roles became their affiliations, from Breakwater's Founding Advisors and Fellows sheet; David Autor is not on that sheet and still reads "Advisor", so his line is needed. The confirmed fellows and advisors went in on 26 November from Breakwater's bios sheet; Bharat Chandar's and Mike Kubzansky's photos followed on 27 November. Becky Lee and Marie Revers (team) and Kyla Scanlon (fellow) were added on 2 December without photos, Kyla also without a bio. On 8 December, from Breakwater's edits of 7 December: six advisors added with bios and photos (Anna Stansbury, Chris Hyams, David Autor, David Deming, Meghan Sullivan, Sayash Kapoor), Kyla Scanlon's bio and photo, and photos for Rachel Lipson, Eilis Klein, Becky Lee and Marie Revers, so everyone on the page now has a photo and a bio. Still open: anyone still marked TBC in the sheet, larger source photos where the supplied one was small (David Autor's is 284 px wide; Anna Stansbury, Sayash Kapoor, David Deming and Marie Revers are also enlarged more than 2x), and social links for fellows and advisors (none supplied). The core team's social links went in on 6 November.*
- [x] Posts: launch set in place. *Six posts: three Ideas pieces by Molly Kinder, three Press & Media items (New York Times, CNN, Platformer). "Our policy agenda" is deleted, so nothing is Featured on Insights or pinned to Our Work; both slots hide themselves until a post is marked.*
- [x] Featured and pinned posts: none at launch (decided 4 November). *Both slots stay hidden until a post is marked Featured or Pin to What we do.*
- [x] Big Questions: four since 2 December (a new third question and reworded answers from Breakwater); questions 1, 2 and 4 are pinned to Home.
- [x] Hidden FAQ blocks on Our People and Join Us: stay hidden (decided 15 October).
- [x] Footer links (2 December): LinkedIn, X and Instagram point to Breakwater's profiles and open in a new tab, on every page; the legal line and the Privacy and Accessibility links were already done.
- [x] Nav and drawer: the phone drawer's first link reads Home and goes to the home page (4 November).
- [x] Join Us page copy and the email address (hello@breakwaterinitiative.org). *The link itself was still the .com address until 2 December; link and text now both use .org.*
- [x] Full read-through of every page (4 November).
- [x] Image rights confirmed (4 November). *The home hero slides, the policy-shop photo and the three question photos were replaced with Breakwater's own shoot on 26 November (hero slides again on 27 November), so no placeholder photos are left on Home; the hero captions are still empty slots.*
- [x] Font licence: ABC Arizona Flare files stay out of the public repo. *Still to confirm with Breakwater that the licence covers the live domain and expected page views.*

## 2. Design QA (D)

- [ ] Compare every page against the design files at 1440 px; check spacing, type sizes, colours, line breaks in headlines. *Headlines were reworded and restaggered on 2 and 3 November; worth one more pass.*
- [ ] Breakpoints: 1920, 1440, 1280, 1024, 768, 390 and 360 px widths, plus a short 1280 x 650 window; nothing overflows horizontally, nothing is cut off. *Fixed on 2 December in narrow desktop windows: the Home "Expertise from every angle" paragraph, the approach slide titles on Our Work, and the Our People hero paragraphs (768 to 923 px). A full pass at every width is still to do.*
- [ ] Phone details: 100svh hero with browser chrome open and closed, drawer menu, tap targets at least 44 px, the sticky nav over light and dark sections.
- [ ] Hover, focus and active states on every link, card, tile and button; the yellow wipes do not leave hairlines.
- [ ] Motion: every intro and scroll reveal plays once, nothing replays on resize, nothing is stuck invisible when a section is scrolled past quickly.
- [ ] Reduced motion: System settings > Accessibility > Reduce motion, then every page is readable with the motion off.
- [ ] Page transitions: crossfade with the nav held still in Chrome, Edge and Safari; plain loads in Firefox; back and forward buttons restore pages cleanly; arriving from a tile glides to the right group.
- [ ] Images: nothing stretched, correct crops and focal points on phones, no missing images on CMS items. *A person with no photo now shows the grey placeholder. On 2 December the Home hero on phones was matched to Max's mock-ups (crop and headline position per photo), the figure in the Home policy-shop photo was raised, and the Our People hero photo was moved clear of the headline.*
- [x] 404 page (27 November): the **Not found** component plus the header, Wave CTA and footer, placed on the 404 utility page in the Designer. *Checked on staging: missing URLs at the top level and under /posts, /people and /work all return status 404 with the new page; the working page is deleted and is not in the sitemap. The password page was never styled and is no longer shown: the password went off on 8 December.*
- [x] Favicon and webclip: both uploaded in Site settings on 4 November (`favicon-dark.png`); staging serves them as the tab icon and the Apple touch icon.
- [ ] Browser matrix: Safari (macOS, iOS), Chrome (macOS, Windows, Android), Firefox, Edge; iPad both orientations.

## 3. Accessibility (D for fixes, anyone to test)

- [x] Keyboard: Escape closes the drawer and the person pop-up, Tab stays inside the open pop-up, focus returns to the card that opened it (29 October). *Still to walk every page with Tab alone and check the order and the focus ring.*
- [ ] Screen reader pass (VoiceOver on Safari): split-line headlines, images' alt text, the drawer and pop-up announcing as dialogs, the cycling hero caption.
- [x] One H1 per page. *Every page has exactly one: a real h1 on Home, Insights (visually hidden) and posts, and the main headline marked level 1 on Our Work, Our People and Join Us.*
- [ ] Colour contrast: body greys on the dark sections and the grey meta text on the beige card against WCAG AA 4.5:1; text over photographs.
- [ ] Forms: visible labels or readable placeholders, error and success states announced, submit button reachable. *Each form has an aria-label; the fields show their names as placeholders.*
- [ ] Zoom to 200 percent in the browser: layout still works, no clipped text.
- [x] Language attribute: `lang="en"` on every page.
- [x] axe audit on staging, 29 October: no A or AA failures; the four best-practice items were fixed (main landmark, Insights h1, form names, pop-up focus trap). *Re-run once the remaining content is in.*

## 4. SEO (D, some C)

- [x] Page titles: every page has one. *The post template's title is bound to the post's Title (4 November).*
- [x] Home page title has its apostrophe (8 December). *It read "Tackling AIs Threat to Work" at launch; the SEO title is now "Breakwater Initiative - Tackling AI's Threat to Work", and the Open Graph and X titles copy it. Published to the live domain and staging at 10:09 UTC and checked on both.*
- [x] Meta descriptions: every page has one. *Home, Our Work, Our People, Our Insights and Join Us were written from each page's own copy on 4 November; Privacy policy and Accessibility had theirs; posts take the Excerpt.*
- [x] Collection templates: the People, Big Questions and FAQs templates all return 404 on staging (none of their item pages is reachable), and each carries a noindex tag in its page head code as a safeguard (4 November); Webflow will not draft a template through the API. *The Authors collection and its template were deleted on 27 November.*
- [x] Open Graph: every page, including posts, shares the Breakwater logo card (`assets/og-breakwater.png`, 1200 x 630) and copies its title and description from the SEO fields (4 November). *Live pages carry the card, title and description (checked on Home, 8 December). Still to do: the LinkedIn Post Inspector and X card validator on the live address.*
- [x] Crawlable internal links: the Insights rows, the post page's Read more rows, the press cards and the agenda card now link to the current post in the published HTML (set to Collection page > Current Post in the Designer, 4 November). *The Featured card on Insights is static and stays `#` until the script fills it.*
- [x] No remaining `#` links (2 December crawl of the seven pages and six posts): the footer's were the last. *What is left is `#` by design, as the script handles it: the menu button and its close button, the filter buttons, Load more, the approach tabs, the Featured card on Insights until a post is marked, and the hidden per-person link slots that stay empty for people without that network. They could become buttons.*
- [x] Heading structure sensible on every page; no empty headings. *Checked 4 November.*
- [x] Alt text: no image on any page is missing an alt attribute. *The press and post images carry alt text from the CMS; decorative images are marked empty.*
- [x] Sitemap: Auto-generate sitemap is on (4 November); `/sitemap.xml` lists the seven static pages and the six posts. *Live on 8 December: `https://breakwaterinitiative.org/sitemap.xml` lists the same thirteen addresses on the live domain, and the live robots.txt blocks nothing and names the sitemap. Staging's robots.txt disallows everything, so the webflow.io copy stays out of search engines.*
- [x] Canonical domain (8 December): `breakwaterinitiative.org` without `www` is the default. *`www` and `http` both answer with a permanent redirect to `https://breakwaterinitiative.org`, and SSL is on.*
- [x] Canonical tag (8 December): Max set Site settings > SEO > Global canonical tag URL to `https://breakwaterinitiative.org` and published at 10:23 UTC. *Checked on the live domain: each of the thirteen pages carries exactly one canonical link, to its own address on breakwaterinitiative.org (Home to the bare domain, no trailing slash). Staging carries the same links, so its pages name the live site as the original.*
- [x] Structured data (2 December): Home carries Organization (name, address, logo, description, the three social profiles) and WebSite (the site's name); every post carries Article (headline, excerpt, date, author, category, first image if it has one). *Built by a short script on each page from the page's own content and address, so nothing needs editing at launch or for a new post. Checked on staging for Home and all six posts; the live Home page and posts carry it (8 December). Still to do: Google's Rich Results test on the live address.*
- [x] Post slugs final. *The three press posts were renamed to the outlet names on 4 November (`new-york-times`, `cnn`, `platformer`); the Ideas slugs are the titles.*
- [ ] llms.txt uploaded. *`llms.txt` in this folder, written on 8 December from the live site's own copy: what Breakwater is, the three strands of work, the four big questions, the people, and links to the five pages, the launch essay and the six earlier posts. Upload it in Site settings > SEO (the LLMS.txt upload), publish to the live domain, and check `https://breakwaterinitiative.org/llms.txt` answers. Upload it once the launch essay is published, since the file links to it. It is a hand-kept file: add a line when a post is published and edit the names when advisors or fellows change.*
- [x] robots.txt reviewed (8 December): nothing to add. *The live file names the sitemap and blocks nothing, which is right: there is no search page, admin area or duplicate content to keep crawlers out of, and the collection templates already return 404. AI crawlers are allowed by default, which matches publishing an llms.txt.*
- [ ] After launch: Google Search Console and Bing Webmaster verified, sitemap submitted, live URL inspected and indexed. *The domain's DNS already has a Google verification record, so the Search Console property may only need the sitemap submitting.*

## 5. Performance (D, some C)

- [x] Hero intro versus LCP: keep the 1.55 s hold before the hero words as designed (decided 4 November).
- [x] Responsive images (4 November). *Every static photo, the heroes included, already serves Webflow's responsive variants (a 500 to 2600 px srcset with sizes), so a 1440 px screen gets the 1080 or 1600 px file. CMS-bound images get no variants from Webflow (the Big Question home photos, the people portraits and the press featured images are served at their upload size), so the three Big Question home photos were re-saved at 1000 px for their 350 to 480 px tiles. The portraits stay at 1080 px, which is what a retina phone needs for a 430 px card; Lighthouse on a 1x desktop counts that as waste. Images added to the CMS later should be uploaded at about twice their display width.*
- [x] Lazy loading below the fold (counted again 2 December, photos only): 5 of 8 on Home (the three hero slides are eager), 6 of 7 on Our Work, 32 of 33 on Our People.
- [x] Eager loading on the hero photos: the first home hero slide and the Our Work, Our People and Join Us heroes load eagerly (set in the Designer, 4 November); everything else stays lazy.
- [x] Home and Our People photos replaced on 26 November (Buffalo and DC shoot; sharper People hero). *Responsive images regenerated in the Designer and all three home hero slides set to Eager the same day: the hero, policy-shop and People hero images now carry a 500 to 2600 px srcset (3200 for the People hero), so a phone gets the 800 px hero files (52 to 58 KB each) and a 1350 px desktop the 1600 px ones (136 to 209 KB). Lighthouse re-run after that:*

  | 26 November | Home | Our Work | Our People | Post (CNN) |
  |---|---|---|---|---|
  | Performance, mobile | 76 | 92 | 81 | 86 |
  | Performance, desktop | 92 | 96 | 86 | 95 |
  | LCP mobile | 5.2 s | 3.0 s | 3.9 s | 3.7 s |
  | Accessibility | 100 | 100 | 100 | 100 |
  | Best practices | 100 | 100 | 100 | 96 |
  | SEO | 66 | 66 | 66 | 66 |

  *Nothing fell with the new photos, and the staging server was steadier this time (0.4 to 1.0 s to first byte). Home mobile is unchanged at 76: its largest paint is the headline, held back by the hero intro, which stays. What Lighthouse still counts as oversized is the three question tiles on Home (1000 px files in 350 to 480 px tiles, which a retina screen needs) and the portraits on Our People (now 22 of them at 1080 px, about 1.2 MB of images on that page).*
- [x] Home hero photos replaced again on 27 November (Max's treated photos and layout; headline re-laid from his second mock-ups the same day). *Responsive images regenerated in the Designer on the second attempt: the three hero files now carry a 500 to 2880 px srcset and load eagerly, so a phone gets the 800 px files (37 to 47 KB each) and a 1350 px desktop the 1600 px ones (97 to 118 KB), lighter than the photos they replaced. Lighthouse run twice after that:*

  | 27 November (run 1, run 2) | Home | Our Work | Our People | Post (CNN) |
  |---|---|---|---|---|
  | Performance, mobile | 74, 75 | 89, 76 | 59, 83 | 89, 58 |
  | Performance, desktop | 88, 89 | 96, 94 | 86, 85 | 87, 95 |
  | LCP mobile | 5.4 s, 5.2 s | 3.3 s, 5.1 s | 6.9 s, 3.8 s | 3.5 s, 10.2 s |
  | Accessibility | 100 | 100 | 100 | 100 |
  | Best practices | 100 | 100 | 100 | 96 |
  | SEO | 66 | 66 | 66 | 66 |

  *Home is back where it was before the swap: 74 to 75 on mobile with a 5.2 to 5.4 s largest paint (76 and 5.2 s on 26 November; 66 and 11.5 s while the variants were missing), and the page is lighter (750 KB on mobile against 790 KB). Home desktop reads 88 to 89 against 92: its largest paint is quicker (1.6 to 1.7 s against 1.8 s) and it downloads less (953 KB against 1,124 KB); the difference is Lighthouse's Speed Index (2.0 s against 0.9 s), which times how the hero paints in, not what is downloaded. Not traced further. The other three pages did not change, and each had one poor run out of two (Our People mobile 59 with the staging server taking 4.0 s to answer; Our Work mobile 76; the post 58 on mobile and 87 on desktop), which is run-to-run noise on staging: their better runs match 26 November.*
- [x] Photos re-exported at higher resolution on 2 December (thirteen files: the Home hero slides, boardroom and new policy-shop photo; the Our Work hero and approach slides; the Our People hero, potter and headphones; the Join Us hero). *Responsive images regenerated in the Designer and published the same day: all thirteen now carry a 500 to 2600 px srcset (to 3200 px for the Home hero slides and the People hero). Per Home hero slide, a 3x phone gets the 1600 px file (101 to 122 KB), a 1920 px monitor the 2000 px one (143 to 167 KB) and a 1440 px retina laptop the 3200 px one (291 to 355 KB). Lighthouse run twice after that, with Join Us added:*

  | 2 December (run 1, run 2) | Home | Our Work | Our People | Join Us | Post (CNN) |
  |---|---|---|---|---|---|
  | Performance, mobile | 75, 76 | 90, 72 | 73, 84 | 82, 91 | 85, 82 |
  | Performance, desktop | 90, 90 | 97, 95 | 87, 86 | 96, 95 | 95, 94 |
  | LCP mobile | 5.1 s, 5.2 s | 3.1 s, 4.9 s | 4.8 s, 3.7 s | 4.4 s, 3.1 s | 3.7 s, 3.9 s |
  | Accessibility | 100 | 100 | 100 | 100 | 100 |
  | Best practices | 100 | 100 | 100 | 100 | 96 |
  | SEO | 66 | 66 | 66 | 66 | 66 |

  *Nothing fell with the larger photos. Home is where it was on 27 November (74 to 75 mobile, 88 to 89 desktop) and downloads 632 KB on Lighthouse's phone and 956 KB on its desktop (750 KB and 953 KB then). The two low mobile runs (Our Work 72, Our People 73) are the ones where the staging server took 1.7 s to answer. Our People downloads 2.0 MB on the phone test, 1.75 MB of it portraits, which is the heavier no-fill portraits of 30 November and not the re-exported photos (its hero is 52 KB there). Join Us, measured for the first time, downloads 2.0 MB on the phone test and 3.9 MB on desktop, and almost none of that is the photo (38 to 98 KB): 1.7 MB per form is Cloudflare Turnstile, the spam check Webflow adds to forms, which loads after the page has painted and does not hold back the scores.*
- [x] Fonts: Regular and Bold are preloaded from the site head (4 November); Italic is not used above the fold and is not preloaded.
- [x] Site settings > Publishing: minify HTML, CSS and JS on (4 November).
- [x] Lighthouse re-run on 4 November (Lighthouse 12 from the terminal, through the password gate), with the hero intro kept as designed. Two runs: the first before the eager heroes and lighter tiles, the second after.

  | | Home | Our Work | Our People | Post (CNN) |
  |---|---|---|---|---|
  | Performance, mobile (run 1 / run 2) | 66 / 76 | 76 / 71 | 83 / 83 | 79 / 83 |
  | Performance, desktop (run 1 / run 2) | 87 / 88 | 93 / 94 | 80 / 62 | 92 / 95 |
  | LCP mobile, run 2 | 5.2 s | 4.9 s | 3.9 s | 3.8 s |
  | Accessibility | 100 | 100 | 100 | 100 |
  | Best practices | 100 | 100 | 100 | 96 |
  | SEO | 66 | 66 | 66 | 66 |

  *The SEO score is only "page is blocked from indexing" (robots.txt while the password is on) and will clear at launch. The spread between runs is the staging server's time to first byte, which swung from 0.5 s to 2.9 s between runs (Our People desktop's 62 is a 2.9 s wait); the live domain, without the password gate, should be steadier. Home mobile is held back by the hero intro, which stays. The post page's 96 is the YouTube embed's third-party cookies. What is left is the people portraits, which Lighthouse counts as oversized on a 1x screen but which a retina phone needs at 1080 px.*
- [x] Total page weight on Our People with the fellows' and advisors' photos in (26 November): about 1.45 MB, of which 1.2 MB is images (the hero plus 22 portraits; three people still have no photo). *Portraits below the fold load lazily, so a visitor who does not scroll downloads far less. On 30 November the fellows' and advisors' photos were re-cut with no background added and are taller files, 1.3 MB for the seventeen against 0.8 MB, so the page is about 0.5 MB heavier; Lighthouse on 2 December measured 2.0 MB on its phone test and 1.4 MB on desktop.*
- [x] Lighthouse on the live domain, 8 December (Lighthouse 12 from the terminal, one run per page, minutes after the site went public):

  | 8 December, live | Home | Our Work | Our People | Join Us | Post (CNN) |
  |---|---|---|---|---|---|
  | Performance, mobile | 77 | 90 | 87 | 84 | 58 |
  | Performance, desktop | 92 | 98 | 96 | 91 | 93 |
  | LCP mobile | 5.7 s | 3.2 s | 3.4 s | 4.2 s | 8.2 s |
  | Accessibility | 100 | 100 | 100 | 100 | 100 |
  | Best practices | 100 | 100 | 100 | 100 | 96 |
  | SEO | 100 | 100 | 100 | 100 | 100 |

  *SEO is 100 on every page now that the password and the blocking robots.txt are gone (66 before). The live server answers in 50 to 170 ms, against 0.4 to 4 s on staging behind the password, and desktop scores are up on every page for it (Our People 96 against 86 to 87). Home mobile is where it has always been, held by the hero intro. The post's mobile 58 is a single slow run (first paint at 7.3 s), the same outlier that page has thrown on one run in two before; its desktop run is 93. Its 96 is still the YouTube player's cookies. Worth one more run, and a look in PageSpeed Insights, which now works on the live address.*

## 6. Forms, integrations and tracking (B decides, D sets)

- [x] Contact form: notification recipients set in Site settings > Forms (4 November). *Still to do now the site is live: one test submission of the contact form and one of the newsletter form from breakwaterinitiative.org, and check both arrive.*
- [x] Newsletter form: no mailing tool connection needed (decided 27 November); sign-ups arrive as Webflow form submissions.
- [x] Spam protection on the forms: not required (decided 27 November).
- [ ] Analytics: nothing connected (no Google tag on the site, data collection off; confirmed on the live pages, 8 December), so launch-day visits are not being counted. *Add GA4 or Plausible via Site settings > Custom code. Hover prerendering is on, so wrap the snippet to wait for `document.prerendering` to become false; otherwise prerendered pages inflate visits. The privacy policy already describes Google Analytics cookies, so the two should match.*
- [ ] Search Console and analytics linked; conversion events for form submits if wanted.
- [x] Cookie consent: not required (decided 27 November).
- [x] Third-party embeds: the three press posts' YouTube and New York Times players checked (27 November).

## 7. Legal and privacy (B)

- [x] Privacy policy written and linked from the footer (`/privacy-policy`, final copy 2 November). *Terms & conditions were dropped on purpose; the Accessibility page (`/accessibility`) is live.*
- [ ] Data retention for form submissions agreed. *The privacy policy states retention periods; confirm they are what Breakwater wants. A cookie notice is not required (decided 27 November).*
- [ ] Company details in the footer or an imprint page if required where Breakwater is registered. *RF Catalytic Capital is named in the privacy policy.*
- [x] Accessibility statement: the Accessibility page.

## 8. Webflow housekeeping (D)

- [x] Authors collection and its template deleted (27 November); the Field notes option was deleted on 4 November and the draft Terms and Company pages are gone.
- [x] Posts category renamed "Press & Media" in the CMS (Max, 2 December). *Checked on staging: the Insights filter, the row tags, the tag on a post and its link back to the filter, and the Press & Media cards on Our Work all follow the new name.*
- [x] Posts category renamed "In the Media" (8 December, from Breakwater's edits of 7 December). *Done on the site: the Insights filter button, the Our Work section label, and the site script, which retitles any tag still reading "Press & Media" before it reads the page, so every tag, the filter, a post's category link and the Our Work cards already say and follow "In the Media" (checked on staging). Max renamed the option itself in the CMS on 8 December; no page's source says "Press & Media" any more.*
- [x] Our Insights filter shows only categories that have a post (8 December). *News has none, so its button is hidden by the site script until a News post is published; a search that finds nothing does not hide buttons. Checked on staging, desktop and phone.*
- [x] Unused classes and assets removed (2 December). *34 unused photos deleted (108 assets down to 74): the old studio hero, the placeholder home photos and tiles, the first People heroes, superseded hero and question crops and the unused Buffalo frames. Each was checked against every published page, the stylesheet, every CMS item and all custom code first; the five with no copy in the repo are saved in `assets/retired/`. 22 unused classes removed (283 styles down to 261): the retired "start" rows, old logo rows and arrows, and the combos hanging off them. The Style manager's Clean up button should now find nothing. **Kept on purpose:** `person-placeholder.webp` (the first person placeholder) is still the stand-in Webflow publishes behind the three CMS-bound portrait images on Our People, so deleting it would leave a broken image reference for people without a photo until the script swaps in the step placeholder. To retire it, pick `person-placeholder-step.webp` on those three Image elements in the Designer (the connector cannot change the stand-in of a bound image), publish, then delete the file. The pop-up's static image already uses the step placeholder. The seventeen fellow and advisor portraits with extended backgrounds (`person-<slug>.webp`) were deleted on 30 November.*
- [x] Navigator checked on every page (2 December): no stray, empty or test blocks. *The only hidden blocks are the two FAQ sections (Our People, Join Us), hidden by decision. The three collection template pages (People, FAQs, Big Questions) are empty and set to noindex. Fixed on the way: the hidden page heading on Our Insights still read "Journal" (now "Our Insights"), and the Join Us email link still pointed at the .com address (now hello@breakwaterinitiative.org, link and text). Left as they are, harmless: the two job links on Join Us carry Webflow's auto-named classes "Link" and "Link 2"; some links keep an unused `href` custom attribute from the build (the published link follows the link setting).*
- [x] Components: Styles, Header, Footer, Wave CTA and Newsletter are single components; no page has a detached copy (checked 2 December). *Breakwater styles, Site header and Footer: one instance on each of the nine pages. Newsletter form: only inside the Footer. Wave CTA: Home, Our Work, Our People, Our Insights, the post template and the 404 page (not on Join Us, Privacy or Accessibility, by design). Not found: the 404 page only. No loose `.nav`, `.foot`, `.wave` or `.news` blocks outside a component on any page.*
- [x] CMS: field help text filled in; Photo on People is optional (grey placeholder when empty); no empty required values on published items.
- [ ] Editor and collaborator access set up for whoever will edit content; a short CMS guide (BUILD-SHEET.md has one) handed over.
- [x] Workspace and site ownership, billing and two-factor authentication on the Webflow accounts: in order (27 November).
- [x] Site plan: adequate for the CMS, bandwidth and forms (27 November).
- [ ] Backups: Webflow keeps versions; note the pre-launch version in Site settings > Backups and restore test once.
- [x] Site settings reviewed (2 December): time zone America/New_York, site name "Breakwater Initiative website", language English; site head and footer code and every page's custom code read line by line. *No test scripts, console output, debugger lines or placeholder text. The footer script is `breakwater.js` with its comments stripped, letter for letter; the two font preloads match the stylesheet's font files; no third-party tags. Cosmetic leftovers only: a few old page names in comments and the `?state=after` switch (used for testing, see BUILD-SHEET.md). **Only visible in the Designer, for Max to glance at:** form notification address and the newsletter form's default success and error messages (section 6), and whether to rename the site in the dashboard before launch.*

## 9. Domain, DNS and hosting (D with B's registrar access)

- [x] Registrar access confirmed; who owns the domain and where the DNS is hosted. *The domain is connected (8 December); its DNS is hosted at Cloudflare.*
- [x] Lower the DNS TTL to 300 seconds a day before launch so the switch propagates fast. *The records answer with 60 seconds (8 December).*
- [x] Note existing MX, SPF, DKIM and DMARC records and leave them untouched; email must keep working. *All four are in place on 8 December: Google mail, an SPF record for Google, a Google DKIM key and a DMARC policy of quarantine.*
- [x] Add the custom domain in Webflow, set the A records (or CNAME for www) exactly as the panel shows, wait for the checks to pass, enable SSL. *Both `breakwaterinitiative.org` and `www` are connected and published; the certificate was issued on 7 December and runs to 7 March 2027 (Webflow renews it).*
- [x] Choose the default domain (www or bare) and confirm the redirect. *Bare; `www` redirects to it.*
- [x] If the domain currently points elsewhere, plan the cut-over time and who is watching. *Cut over; the site went public at 09:50 UTC on 8 December.*

## 10. Launch day runbook

Status on 8 December, after the site went public:

1. Final content freeze and a last full read-through. *Max's call; the launch essay is still a draft.*
2. Password off in Site settings > General. **Done, 09:50 UTC.**
3. Confirm the custom domain and SSL are green; publish to the custom domain. **Done.** *Note for later changes: a publish from the connector goes to staging only; the live domain changes when the site is published to the custom domain, from the Designer or on request. CMS items go live everywhere as soon as they are published.*
4. Crawl the live domain: every page returns 200, no `#` links, no staging URLs, no mixed content, forms submit. **Done except the forms:** thirteen pages return 200, missing addresses return the 404 page, no staging addresses or plain-http references in any page. *Open: one test submission of each form.*
5. Run PageSpeed Insights, the Rich Results test and the LinkedIn and X share previews on the live URL. *Lighthouse run on the live domain (section 5). Open: Rich Results test and the two share previews.*
6. Verify Search Console on the live domain and submit the sitemap; check analytics is receiving. *Open; no analytics is connected.*
7. Put the DNS TTL back up a day later. *Open; it is 60 seconds now.*
8. Staging. *The password is one setting for all domains, so staging is open too. Its robots.txt disallows everything, so it will not be indexed, but anyone with the address can read it, including changes published there for review before they go live.*

## 11. After launch

- [ ] 24 hours: analytics and form submissions confirmed, SSL renewing, no errors in Search Console.
- [ ] One week: indexing coverage, Core Web Vitals in PSI field data starting to appear, broken link crawl (Screaming Frog or a free crawler).
- [ ] One month: Lighthouse re-run, content cadence for Insights, people updates, review any spam on the forms.
- [ ] Maintenance: who publishes, how changes are made (this repo's BUILD-SHEET.md is the manual), and how to reach the developer.

## 12. Handover pack

- [ ] BUILD-SHEET.md and this checklist, with the live and staging addresses. *There is no site password any more.*
- [ ] Logins: Webflow workspace, domain registrar, analytics, mailing tool, form inbox.
- [ ] A short recorded walkthrough of editing a post, a person and a big question in the Editor.
- [ ] Source files: the design, the font licence, the photo licences.
