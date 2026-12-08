# Breakwater homepage: Webflow build sheet

Build the page with native Webflow elements, give them the class names below, and paste in three snippets. The stylesheet and script do the layout and motion. You do not need to style anything in the Style panel, and no Webflow Interactions are used.

`reference.html` in this folder is the page built exactly this way. Open it through a local server and use it as the target.

## Status: built in Webflow on 5 October 2026 (What we do 7 October, Who we are, Journal and Contact 12 October)

Updated 6 October 2026: mobile menu drawer added (hamburger in `.menu.right`, `.drawer` after the nav), styles embed and footer script updated, published to staging.
Desktop alignment (6 October): the script now measures two font-dependent alignments on load and resize and writes them as inline variables: the "a plan" baseline sits exactly on the bottom edge of the tailor photo (`--bt` on `.big`), and the bottom of "More about us" sits on the baseline of "government" (`--ct`/`--cb` on `.bridge-copy`). The stylesheet fallbacks are exact while the headline sizes are uncapped. The footer Subscribe button gets a yellow hover wipe like the other buttons: the script wraps the submit input in `span.news-btn` (do not build it), and the label copy comes from the button's value.

Phone layout (6 October): the "Over the next decade" section has equal 9vw top and bottom padding with 9vw between the first paragraph and the photo; the photo (92vw wide) starts 29vw in and runs off the right edge; the headline (15.6vw, line-height 1.04) overlaps it so the baseline of "Right" sits exactly on the photo's bottom edge (the script measures the offset into `--ov`), its lines step right by 0 / 10 / 19.7 / 37.9 / 31vw, and it sits 4.4vw above the closing paragraph. The "Who" paragraphs are 1.4em apart with 2.1em before the button. The "We bridge" section keeps its two backgrounds on phones: light above, beige from the people block down (a pseudo-element on `.people-title`, nothing to build), and "More about us" becomes a padded 16px button 38px below the copy. In the wave section rows 1 and 3 are three-column grids with a 16vw hole, so the mark sits centred between "is coming" and "help us" and "The" sits centred over "is coming"; "breakwater" is right-aligned to the gutter, the headline rows touch (no margin between them, so the highlights stack), and the gap before the button is 6vw.

Headline sizes (6 October): the section headlines are `clamp(56px, 7.6vw, 120px)` on desktop; the hero keeps its own `clamp(40px, 6.1vw, 96px)` there (variable "Hero and wave headline size"). On phones every headline except the question cards and the wave section is 15vw, and the script keeps each hero word inside the 20px gutters by clamping its offset. The team photo in the "Who" section is positioned by the script so the mask's lower-left edge (74.93% down the box) sits on the baseline of "policy shop" (`--tt` on `.slot-team`). The wave mark on phones is 9vw wide.

Later on 6 October: the rotated hero caption now shows on phones (bottom left, 11px), and the yellow highlights in the "Who" headline wipe in from the left as the lines land, on every breakpoint, instead of showing from the start. The script copies each highlighted word into `data-text` for this, the same way it does for hover wipes.

The page described below has been built in the **Breakwater Initiative website** project through the Webflow connector, and published to staging at https://breakwater-initiative-website.webflow.io/. This sheet now documents how it was built and how to extend it.

What differs from a hand build:

- **Every class has one neutral style in Webflow**, `outline-offset: 0px`. Webflow's HTML import drops classes that have no styles, so each class carries this single no-op property to keep its name. It has no visual effect. Leave it in place, and still do not style these classes in the Style panel.
- **Section wrappers use semantic tags**: the nav is a `header`, sections are `section`, the footer is `footer`.
- **Head code holds one extra line**, a style rule that removes the default margin on the native form wrapper inside the footer newsletter. The same rule is in `breakwater.css`.
- **Footer code holds a comment-free copy** of `breakwater.js`. The logic is identical.
- **Images are set to Webflow's default lazy loading.** Switch the three hero images and the two nav logo images to Eager in the Designer (Image settings > Load).

## Design tokens: edit these in Webflow's Variables panel

Colours and key sizes are Webflow Variables in the **Breakwater** collection. Change a value there and the whole page follows, in the Designer canvas and on the published site.

| Variable | Default | Controls |
| --- | --- | --- |
| Dark | `#2B2929` | Off-black grounds, text, word boxes, buttons |
| Beige | `#DFD8D0` | The people band behind the tiles |
| Light | `#EEEDEC` | Off-white grounds, light text, question blocks, footer hairlines |
| Yellow | `#F6F675` | Highlights, hover wipes, tile overlay, the wave section |
| Body copy size (vw) | `1.95` | Paragraph text on desktop |
| Headline size (vw) | `7.6` | "Right now", "The Breakwater Initiative", "We bridge the gap" on desktop |
| Hero and wave headline size (vw) | `6.1` | The hero and wave headlines on desktop |
| Page gutter | `2.8vw` | Left and right page margin on desktop |

- **Sizes are in viewport-width units.** 1vw is 14.4px on the 1440px design, so 7.6 gives a 109px headline. Each keeps a minimum and a proportional maximum, so text stops growing on very wide screens exactly as before.
- **Phone sizes are not tokens.** Below 768px the headline sizes and gutter come from the mobile block in the stylesheet.
- **Positions don't follow the sizes.** The layout is placed in fixed viewport units, so a large change to a headline size can make it collide with a photo or paragraph. Small adjustments are safe.
- **The logo files have their colours baked in.** The yellow nav logo is an SVG, so it does not follow the Yellow variable.
- **How it's wired.** A second Code Embed, "Breakwater tokens", sits directly after the styles embed and maps each variable onto the stylesheet. It must stay after the styles embed. Its source is `webflow-2b-tokens-embed.html`.

## What's in this folder

| File | Use |
| --- | --- |
| `webflow-1-head.html` | Paste into Site settings > Custom code > Head code |
| `webflow-2-styles-embed.html` | Paste into Code Embed elements at the top of the page (three, in the order the file gives) |
| `webflow-2b-tokens-embed.html` | Paste into a second Code Embed directly after the styles embed |
| `webflow-3-footer.html` | Paste into Site settings > Custom code > Footer code |
| `breakwater.css`, `breakwater.js` | Readable source of snippets 2 and 3. Edit these, not the snippets |
| `what-we-do.html` | Reference build of the What we do page, the Webflow way |
| `who-we-are.html`, `journal.html`, `post.html`, `contact.html` | Reference builds of the Who we are, Journal, post and Contact pages |
| `reference.html` | Working reference built the Webflow way |
| `assets/` | Photos, both logos and the font to upload |

The stylesheet is now about 52,000 characters, over Webflow's 50,000-character limit for one Code Embed, so the `Breakwater styles` component holds it in two embeds back to back (`tools/styles-a.min.css` and `tools/styles-b.min.css`, written by `tools/minify.py`, split at the `.wwa-hero` rule so a change in one half leaves the other untouched), then a small third embed for later fixes (`tools/styles-c.min.css`, the "Later fixes" section at the end of `breakwater.css`, added 30 November), followed by the tokens embed. Small CSS corrections go in that third embed, so the two big ones never need pasting again for a small change. The script is about 28,000 characters. If Webflow rejects the styles embed for length, split it across two embeds at any `}`.

## Set-up, in order

1. **Font.** Site settings > Fonts holds the four licensed ABC Arizona Flare woff2 files (Regular, Italic, Bold, Bold Italic) under the family name `Arizona Flare`. Done; see the Font section below.
2. **Assets.** Upload everything else in `assets/` to the Assets panel.
3. **Head code.** Paste `webflow-1-head.html`.
4. **Styles.** Add a Code Embed as the first element in the page body and paste `webflow-2-styles-embed.html`. An embed is used so the styles show on the Designer canvas. Turning it into a Component lets you reuse it on other pages.
5. **Footer code.** Paste `webflow-3-footer.html`.
6. **Build the elements** below, top to bottom.
7. **Publish to staging** to see motion. The Designer canvas shows the finished state of every section, because scripts do not run there.

Custom code needs a paid site plan or a paid Workspace.

## Rules of thumb while building

- **Classes only.** Type the class names exactly, lower case. Where two names are listed, add both. Webflow will show the second as a combo class, which is fine.
- **Leave the Style panel alone** for these classes. The stylesheet sets everything. Styles added in Webflow can override it.
- **Use plain elements.** Div Block, Link Block, Text Link, Text Block, Paragraph, Heading, Image. Do not use the Navbar, Slider, Grid or Container components.
- **Order matters** inside headlines, the hero image stack and the menus. Offsets and stagger delays are assigned by position.
- **Added by the script, so don't build them:** the arrows on the nav button, tiles and question blocks, the stepped mark on question blocks, the two wrappers inside masked photos, the hover label copies, the arrow on the drawer's "Get involved" link, and the wrapper around the footer Subscribe button.

## Element tree

Notation: `Element type .class .second-class`. Indentation means nesting. Text in quotes is the content.

### Nav

```
Div Block .nav                               (optional: set Tag to Header)
  Div Block .menu .left
    Text Link .wipe            "What we do"
    Text Link .wipe            "Who we are"
  Link Block .logo
    Div Block .lrow .ltop > Div Block .ltxt > Image   logo-yellow.svg     (the BREAKWATER block)
    Div Block .lrow .lbot > Div Block .ltxt > Image   logo-yellow.svg     (the INITIATIVE block; same file twice)
  Div Block .menu .right
    Text Link .wipe            "Journal"
    Text Link .nav-btn .wipe   "Get involved"
    Link Block .burger         (aria-label "Menu"; shown below 768px only)
      Div Block .burger-ico
```

### Mobile menu drawer (sibling of the nav, directly after it)

```
Div Block .drawer                            (yellow full-screen drawer, below 768px only)
  Div Block .drawer-top
    Div Block .drawer-mark                   (the dark stepped mark)
    Link Block .drawer-close                 (aria-label "Close menu"; the X is drawn by CSS)
  Div Block .drawer-links                    (optional: set Tag to Nav)
    Text Link .mlink           "Home" (links to the home page)
    Text Link .mlink           "What we do"
    Text Link .mlink           "Who we are"
    Text Link .mlink           "Journal"
    Text Link .mlink .mcta     "Get involved"
```

Below 768px the nav drops the text links and shows the wordmark on the left and the hamburger on the right; the scrolled dark bar keeps the hamburger. Tapping it opens the drawer: the yellow panel wipes in from the right with the links against the right edge, then each link slides left as its highlight wipes in from the left. Closing wipes the panel out to the right with the links drifting after it. The script measures the right-edge offsets, adds the arrow to "Get involved", closes on Escape and on any link tap, and locks page scroll while open. Above 767px the drawer and hamburger are `display: none`, so the desktop nav is unchanged.

The drawer's top padding (20px) puts the mark and the X on the same line as the nav's wordmark and hamburger.

In the Designer canvas (no script) the drawer shows as a yellow block at the top of the page on the mobile breakpoints, so its links can be edited; on the published site it is hidden until opened.

Set both logo images to load Eager, not Lazy.

### Hero

```
Div Block .hero                              (optional: Tag Section)
  Div Block .hero-mark
    Div Block .mark-shape
  Text Block .fig                            type the first caption; the script swaps it per photo
  Div Block .hero-img
    Image                      hero-sculptor.jpg
    Image                      hero-accountant.jpg
    Image                      hero-welder.jpg
  Heading H1 .hero-text        "The future of work is still ours to shape"
```

**Heading lines.** Inside the H1, select each line's words and wrap them in a span with class `word`. Five spans, in this order: `The`, `future`, `of work`, `is still ours`, `to shape`.

**Custom attributes on each hero Image** (Element settings > Custom attributes). Set all three images to load Eager.

| Image | data-fig | data-caption | data-x | data-pos |
| --- | --- | --- | --- | --- |
| hero-sculptor | `Fig 1.1` | `Chloe Bernardt, sculptor & clay modeller` | `-14.9,-26,-21,-7.4` | `0% 50%` |
| hero-accountant | `Fig 1.2` | `Mary Yan, accountant, New York` | `-9.3,-19.2,-15.7,-4.4` | `25% 50%` |
| hero-welder | `Fig 1.3` | `James Gray, industrial welder, Adelaide` | `-9.6,-1,-13.1,1.3` | `25% 50%` |

- `data-x` holds the horizontal offsets for lines 2 to 5, in viewport-width units measured from the page centre. Line 1 is always centred.
- `data-pos` is the photo's crop anchor.
- The first image is the one shown on load. Add or remove images freely. The cycle follows whatever is there.

### Why: "Right now, nobody has a plan"

```
Div Block .why                               (optional: Tag Section)
  Paragraph .para .p1          "Over the next decade, AI will upend work as we know it. Whole job..."
  Div Block .slot .slot-tailor .right
    Div Block .pic .from-right .mask-tailor
      Image                    photo-tailor.jpg
  Text Block .fig              "(Fig 2) Mark Klattenburgh, Atelier at Edwin Jeans Co."
  Div Block .big
    Text Block .line           "Right"
    Text Block .line           "now,"
    Text Block .line           "nobody"       wrap the word in a span with class hl
    Text Block .line           "has"
    Text Block .line           "a plan"
  Paragraph .para .p3          "To most people, AI feels like an unstoppable wave..."
```

- Bold the first sentence of the first paragraph.
- Bold `(Fig 2)` in the caption.
- On `.big`, add custom attributes `role` = `heading`, `aria-level` = `2`, `aria-label` = `Right now, nobody has a plan`. The headline is built from separate lines so they can move independently, and these attributes make it read as one heading.

### Who: "The Breakwater Initiative is an action-oriented policy shop"

```
Div Block .who                               (optional: Tag Section)
  Div Block .who-title
    Text Block .line           "The"          wrap in span.hl
    Text Block .line           "Breakwater"   wrap in span.hl
    Text Block .line           "Initiative is"   wrap only "Initiative" in span.hl
    Text Block .line           "an action-"
    Text Block .line           "oriented"
    Text Block .line           "policy shop"
  Div Block .slot .slot-team .right
    Text Block .cap .cap-tr    "(Fig 5) Staff at Meredian Systems, Pittsburgh, reviewing how new automation tools will affect day to day operations"
    Div Block .pic .from-right
      Image                    photo-team.jpg
  Paragraph .para .p1          "Independent of industry and political tribe; pioneering the solutions..."
  Paragraph .para .p2          "We ask the hard questions and stay in the room for the answer..."
  Text Link .cta .wipe         "Our work & solutions"
  Div Block .qs
    Link Block .question
      Div Block .qtext
        Text Block .qline      "How do we"
        Text Block .qline      "manage the"
        Text Block .qline      "pace of job"
        Text Block .qline      "loss?"
    Link Block .question       "How can" / "and should" / "we share the" / "gains of AI?"
    Link Block .question       "How might" / "we reconcile" / "work and" / "purpose?"
```

- Bold `(Fig 5)` in the caption.
- On `.who-title`: `role` = `heading`, `aria-level` = `2`, `aria-label` = `The Breakwater Initiative is an action-oriented policy shop`.
- The three question blocks share one structure. Build one, then duplicate it.

### Bridge: "We bridge the gap between tech and big government"

```
Div Block .bridge                            (optional: Tag Section)
  Div Block .bridge-title
    Text Block .line           "We bridge"    wrap in span.hl
    Text Block .line           "the gap"      wrap in span.hl
    Text Block .line           "between tech"
    Text Block .line           "and big"
    Text Block .line           "government"
  Div Block .bridge-copy
    Paragraph .para            "Our organisation combines deep policy expertise and networks..."
    Text Link .more .wipe      "More about us"
  Text Block .people-title     "Meet our people"
  Div Block .tiles
    Link Block .tile
      Image                    people-core.jpg
      Div Block .tile-title
        Div Block .trow
          Text Block .tline    "Core"
        Div Block .trow
          Text Block .tline    "team"
    Link Block .tile           people-fellows.jpg, "Breakwater" / "fellows"
    Link Block .tile           people-advisors.jpg, "Our" / "advisors"
```

- On `.bridge-title`: `role` = `heading`, `aria-level` = `2`, `aria-label` = `We bridge the gap between tech and big government`.

### Wave: "The wave is coming, help us build the breakwater"

```
Div Block .wave                              (optional: Tag Section)
  Div Block .wave-mark
    Div Block .mark-shape
  Div Block .wave-text
    Div Block .wave-row
      Text Block .word         "The"
    Div Block .wave-row
      Text Block .word         "wave"
    Div Block .wave-row
      Text Block .word         "is coming"
      Text Block .word         "help us"
    Div Block .wave-row
      Text Block .word         "build the"
    Div Block .wave-row
      Text Block .word         "breakwater"
  Paragraph .para .p1          "Policy takes time. If we don't act now, we will miss the window..."
  Text Link .cta-dark .wipe    "Contact us"
```

- On `.wave-text`: `role` = `heading`, `aria-level` = `2`, `aria-label` = `The wave is coming. Help us build the breakwater`.

### Footer

```
Div Block .foot                              (optional: Tag Footer)
  Div Block .foot-top
    Div Block .foot-about
      Link Block .foot-logo
        Image                  logo-light.svg
      Paragraph                "An action-oriented policy shop — independent of industry..."
                               make "Company setup & legals" an inline link
    Form Block .news
      Label                    "The occasional briefing on the future of work. No noise."
      Div Block .news-row
        Email field .news-input      placeholder "Email address"
        Submit button .news-submit   "Subscribe"
  Div Block .foot-bottom
    Paragraph .legal           "© 2026 The Breakwater Initiative. All rights reserved..."
    Div Block .foot-links
      Text Link .wipe          "LinkedIn"
      Text Link .wipe          "X"
      Text Link .wipe          "Terms & conditions"
      Text Link .wipe          "Privacy policy"
```

- Put the class `news` on the Form Block wrapper, not on the inner form.
- The form uses Webflow's own submission and success message. The Subscribe button changes colour on hover instead of wiping, because form buttons can't carry the wipe.

## What we do page (built 7 October 2026)

Reference build: `what-we-do.html`. Page slug `/what-we-do`. The page is built from shared components plus four new sections; the stylesheet and script cover both pages.

**Components** (group "Breakwater" in the Components panel). Drop these on every new page in this order: `Breakwater styles` (first), `Site header` (nav plus the mobile drawer), then the page's sections, then `Wave CTA` and `Footer`. `Newsletter form` is nested in the footer and also used on its own in the "Coming soon" row.

**Nav on light pages.** Give the first section the class `light-top` and the menu text turns dark until the bar sticks (the script adds `.on-light`; a `:has()` rule covers the Designer canvas).

```
Section .wwd-hero .light-top
  Div Block .wwd-title .sec-title     lines: "An" / "action"(hl) / "oriented"(hl) / "policy" / "shop"
  Div Block .slot .slot-wwd .right > Div Block .pic .from-right .mask-tailor > Image   (wwd-hero-headphones.webp)
  Div Block .fig                      rotated caption in the mask's top-right notch
  Paragraph .para .p1 / .para .p2
  Div Block .wwd-mark                 the small stepped mark under the second paragraph

Section .prong                        "A three pronged approach"
  Div Block .prong-title .sec-title
  Div Block .prong-stage              300vh tall: the scroll distance that drives the tabs
    Div Block .prong-pin              sticky, fills the viewport
      Div Block .slot .prong-slot > Div Block .pic .from-right > Image x3   (one per tab, in tab order)
        Div Block .prong-tabs > Div Block .ptabs > Text Link .ptab x3 ("One", "Two", "Three")
                              > Div Block .ptitles > Div Block .ptitle x3 (one title per tab)
      Div Block .prong-paras > Div Block .pset x3 > Paragraph .ppara x2   (two paragraphs per tab)
  Link Block .agenda                  the policy agenda card (links to the post); 40px padding, columns meet on their last baselines
    Div Block .agenda-title > Div Block .line .wipe x3 ("Our" / "policy" / "agenda")
    Div Block .agenda-body > Paragraph, Div Block .agenda-meta (> .tag "Ideas", .sep "/", date, author)

Section .faq
  Div Block .faq-title .sec-title     lines: "Answering" / "the big" / "questions" / "with [hl]action,[/hl]" / "[hl]not words[/hl]"
  Div Block .faq-list > Collection List (FAQs, sorted by Order ascending)
    Collection Item > Div Block .faq-item
      Div Block .faq-q > Text Block (bound to Question), Div Block .faq-ico
      Div Block .faq-a > Rich Text .faq-rich (bound to Answer)

Section .start                        "We've made a start"
  Div Block .start-title .sec-title .dark-title   (first three lines wrapped in .hl)
  Div Block .slot .slot-start .right > Div Block .cap .cap-tr, Div Block .pic .from-right > Image (photo-team.jpg)
  Div Block .srows
    Link Block .srow > .snum "01", .srow-title .wipe "Early career lab", Paragraph .sdesc
    Link Block .srow > .snum "02", .srow-title .wipe "Invisible Disruption", Paragraph .sdesc
    Div Block .srow .soon > .snum, .srow-title "Coming soon...", Div Block .sdesc > Paragraph + Newsletter form component
```

**How the three-pronged section behaves.** The headline sits 40px above the photo. Scrolling through the stage pins the photo, tabs and paragraphs, and the photo grows to fill the viewport between 40px of padding top and bottom. The photo drifts slowly right to left inside its mask as you scroll, and each new shot slides in over the last one like the home hero. Progress is split evenly across the tabs: the active tab's yellow fill grows left to right, finished tabs stay filled, and the title, photo and paragraphs swap when a tab completes. Clicking a tab scrolls to it. Tabs Two and Three carry placeholder copy and borrowed photos until the real content arrives.

**FAQs** live in the "FAQs" collection (Question, Answer as rich text, Order). The script opens the first item and keeps one open at a time. In the Designer canvas every answer shows expanded so they can be edited. The Collection List currently has no sort set (the connector could not save one), so items show newest first; the six items were created in reverse so they read in order. Before adding more FAQs, open the Collection List settings in the Designer and set Sort to Order, ascending.

**Measured alignments on this page** (set by the script on load and resize, with stylesheet fallbacks): the hero is lifted so the photo's top edge sits as far below the logo as the logo sits below the top of the screen (`--up` on `.wwd-hero`); the hero's "shop" baseline sits on the photo's bottom edge and the mask's lower-left step on the "oriented" baseline (`--wt` on `.wwd-title`, `--notch` on `.slot-wwd`); the "made a start" photo's bottom edge sits on the "more to come" baseline (`--st` on `.slot-start`). FAQ dividers: one line above each item plus one under the list, because Webflow wraps each item in its own Collection Item. Type sizes on desktop: prong paragraphs, agenda copy and meta, and the start-row descriptions are 20px; FAQ answers 18px; prong tab titles 32px. Phones keep their own sizes.

Phone layout on this page (8 October): the hero and "made a start" photos start on the 20px text gutter and run off the right edge. The three-pronged block keeps 40px between the headline and the photo; the pinned block is at least one screen tall, the photo grows to fill whatever the tabs and copy leave (never under 40vw), the tab title stays 32px, and the paragraphs sit 20px below it, 20px apart (inactive titles are taken out of the flow so only the visible one sets that gap). The agenda meta line matches the paragraph size on every breakpoint (15px on phones). The "made a start" rows are a single column with the number or infinity sign above the title; the hover arrow is hidden on phones.

**Test tooling** lives in `tools/`: `cdp.py` drives headless Chrome (screenshots and measurements), `fullshot.py` takes full-page captures, and the `.js` files are measurement snippets.

**Placeholders to replace:** hero caption, tab Two and Three content, the policy agenda summary and link, FAQ answers two to six, the two "made a start" links.

## Who we are page (built 12 October 2026)

Reference build: `who-we-are.html`. Page slug `/who-we-are`. Same recipe as What we do: `Breakwater styles`, `Site header`, the page's sections, `Wave CTA`, `Footer`. The nav and drawer links for "What we do" and "Who we are" now point at their pages.

```
Section .wwa-hero .light-top
  Div Block .wwa-title .sec-title     lines: "Where" / "frontier" / "AI"(hl) / "knowledge meets"(hl) / "policy experience"(hl)
  Div Block .slot .slot-studio .right > .cap .cap-tr, .pic .from-right > Image (wwa-hero-studio.webp)
  Paragraph .para .p1
  Div Block .slot .slot-potter .right > .cap .cap-bl, .pic .from-right > Image (wwa-potter.webp)
  Paragraph .para .p2
  Div Block .slot .slot-headphones .left > .cap .cap-tr, .pic .from-left > Image (wwd-hero-headphones.webp)
  Paragraph .para .p3

Section .pgroup .pgroup-team      custom attribute data-group="Core team"        (beige)
Section .pgroup .pgroup-fellows   data-group="Breakwater fellows"                (light)
Section .pgroup .pgroup-advisors  data-group="Our advisors"                      (beige)
  each: Div Block .pgroup-title .sec-title (two lines, second wrapped in .hl), Paragraph .para .pgroup-intro,
        Div Block .pgrid .cols-3 (team) or .pgrid .cols-4 (fellows, advisors) > Collection List (People)   (the grid is styled on Webflow's .w-dyn-items; the reference page wraps its cards in .pcards for the same effect)
          Collection Item > Div Block .person
            Div Block .person-pic > Image (bound to Photo)
            Div Block .person-bar > Div .person-name .wipe (Name), Div .person-role (Role), Div .person-about > span "About", span .arr
            Div Block .person-data (hidden) > Div .person-cat (Category), Rich Text .person-bio (Bio), Text Link .person-link (LinkedIn)

Div Block .modal (the shared pop-up; hidden until a card is clicked)
  .modal-bg, .modal-panel > .modal-photo > Image, .modal-body > .modal-name, .modal-role, .modal-bio, Text Link .modal-link .wipe, Text Link .modal-close

Section .faq .faq-dark
  Div Block .faq-title .sec-title .dark-title   lines: "Frequently" / "asked" / "questions"(hl)
  Div Block .faq-list > Collection List (Who we are FAQs) > same item structure as What we do
```

**People** live in the "People" collection: Name, Category (Core team / Breakwater fellows / Our advisors), Photo, Role, Bio (rich text), LinkedIn, Order. All three grids read the whole collection; the script keeps only the cards whose Category matches the section's `data-group`, so no Collection List filter is needed (one can still be added in the Designer, which also tidies the canvas). Items show newest first because the connector cannot save a sort; the 23 placeholders were created in reverse so each group reads 1, 2, 3. Set Sort to Order ascending in the Designer before adding real people.

**Cards.** Hovering a card wipes a yellow highlight across the name, turns the About button yellow and slides in an arrow. Clicking anywhere on the card (or Enter/Space when focused) opens the pop-up: the script copies the photo, name, role, bio and LinkedIn link from that card's hidden `.person-data` into the single `.modal`, wipes the panel in from the left over a 90% dark overlay, and locks scroll. Escape, the X or the overlay closes it. The LinkedIn button is hidden when the field is empty.

**Who we are FAQs** is a second collection (Question, Answer, Order) so the two pages' accordions are edited separately. The existing "FAQs" collection is the What we do (big questions) one; the connector cannot rename collections, so rename it in the Designer if you want the names to match the pages.

**Hero alignment.** The hero is lifted so the photo's top edge sits as far below the logo as the logo sits below the top of the screen (`--up` on `.wwa-hero`; every top in the section subtracts it). "Where", "frontier" and "AI" share a right edge half an em left of the photo; "knowledge meets" starts on the gutter; "policy experience" ends half an em inside the photo's right edge. The highlights are exactly one line tall so they touch. The script sizes the photo so its bottom edge sits on the "knowledge meets" baseline, its lower-left step on the "AI" baseline, and the step's upright one gap right of the "knowledge meets" fill, where the gap is the one the font leaves between a baseline and the next line's fill, so the three gaps around the fills match (`--sh`, `--nx`, `--ny` on `.slot-studio`). The headline uses the hero size token (same as the What we do hero). The group intros are split into their wrapped lines by the script and slide in after the title lines: each line starts right-aligned to the shared edge and lands left-aligned, like the title.

**Phones.** Headline 11vw so "policy experience" fits; the studio photo starts on the gutter and bleeds right, the potter photo bleeds right, the headphones photo bleeds left; the two small captions are hidden. Groups are two columns; the About button drops under the role. The pop-up fills the screen with the photo on top and a light X over it.

**Placeholders to replace:** the three hero captions, the three group intros, every person except Molly Kinder (all use the same portrait and a one-line bio), and FAQ answers two to six.

## Journal and post pages (built 12 October 2026)

Reference builds: `journal.html` and `post.html`. Page slugs `/journal` and `/posts/<slug>` (the Posts collection page). Same recipe: `Breakwater styles`, `Site header`, the page's sections, `Wave CTA`, `Footer`. The nav and drawer "Journal" links point at the Journal page.

```
Section .journal .light-top
  Link Block .agenda .jfeat (href "#")                       the Featured card; the script fills it from the most recent featured post
    Div Block .jlabel "Featured", Div Block .agenda-title, Div Block .agenda-body > Paragraph .agenda-ex, Div Block .agenda-meta > .tag .jcat, .sep, .jdate, .sep, .jauthor
  Div Block .jfilter
    Link .jcat-btn .wipe .on  data-cat="All"      then one Link .jcat-btn .wipe per category (data-cat = the category name, exactly as in the CMS)
    Div Block .jsearch > Code Embed: <input class="jsearch-input" type="search" placeholder="Search" aria-label="Search posts" autocomplete="off">
  Div Block .jrows > Collection List (Posts)
    Collection Item > Link Block .jrow (custom attribute data-slug bound to Slug)
      Div Block .jrow-main > Div .jrow-title .wipe (Title), Div .jrow-ex (Excerpt)
      Div Block .jrow-meta > Div .tag .jcat (Category), span .sep "/", Div .jdate (Date), span .sep "/", Div .jauthor (Author)
      Div Block .jdata (hidden) > Div .jfeat-flag (Featured)
  Paragraph .jempty "No posts match that."
  Link .jmore .wipe "Load more"

Posts template page
Section .post .light-top
  Div Block .post-wrap > H1 .post-title (Title), Paragraph .post-ex (Excerpt),
    Div Block .post-meta > Link Block .tag .post-cat .wipe (href "/journal") > Div .post-cat-text (Category), span .sep, Div .post-date (Date), span .sep, Div .post-author (Author),
    Rich Text .post-body (Body)
Section .readmore
  Div Block .jlabel .readmore-label "Read more…"
  Div Block .jrows > Collection List (Posts) > the same .jrow item as the journal
```

**Posts** live in the "Posts" collection: Title, Slug, Category (News / Press & media / Ideas / Field notes), Author (plain text), Featured (Yes / No), Date, Excerpt, Body (rich text: headings, lists, links, images, video embeds). There are no featured images. Author started life as a reference to an "Authors" collection and Featured as a switch, but the connector cannot bind either kind of field to text, so they became a plain text field and a Yes/No option; the empty "Authors" collection can be deleted in the Designer. Twelve placeholder posts exist (two marked Yes).

**What the script does.** Both lists read the whole collection and the script does the rest, so no Designer filter, sort or limit is needed: it sorts rows newest first by Date, turns each row's `data-slug` into its page link, rewrites dates as "9th September 2026", moves the most recent post marked Yes into the Featured card (title split into lines so each wipes yellow on hover, yellow arrow bottom right) and drops it from the list, shows ten rows, adds ten per "Load more", filters by the clicked category (All by default; the active one holds the yellow highlight, the others wipe on hover), and searches title, excerpt, author and category as you type. Rows wipe their title yellow and show an arrow on hover; row columns sit on a shared bottom edge. Opening `/journal?cat=Ideas` starts with that category selected, which is where the post page's category tag links (the script builds the link from the tag's text). On a post, Read more shows three posts from the same category, topped up from the other categories when there are fewer than three, and hides itself if there are none. A Collection List shows at most 100 items; above that, add a second list or paginate in the Designer.

**Phones.** Featured card stacks; filters wrap with the search on its own line; each row stacks title, excerpt and meta; the post body runs gutter to gutter.

## Contact page (built 12 October 2026)

Reference build: `contact.html`. Page slug `/contact`. Recipe: `Breakwater styles`, `Site header`, the three sections, `Footer`. No `Wave CTA`, because this page is where that call to action leads: the nav and drawer "Get involved" buttons and the wave's "Contact us" all point here.

```
Section .chero
  Div Block .chero-img > Image (wwd-hero-headphones.webp)
  Div Block .ctitle .sec-title     lines: "Play" / "a part" / "in the" / "solution", each a dark block placed by --x
Section .contact
  Div Block .contact-copy > Paragraph .cpara, Paragraph .cpara (with Text Link .cmail .wipe to the email address)
  Div Block .cform-box > Form Block .cform (form name "Contact")
    Div Block .cform-row > Input .cfield (Name, required), Input .cfield (Email, required)
    Textarea .carea (Message, required), Submit .csubmit
    success and error messages (styled by .cform-box .w-form-done / .w-form-fail)
Section .faq .faq-dark   custom attribute data-location="Contact"
  Div Block .faq-title .sec-title .dark-title, Div Block .faq-list > Collection List (Who we are FAQs)
    Collection Item > Div Block .faq-item > Div .faq-loc (Location, hidden), Div .faq-q > Div (Question), Div .faq-ico; Div .faq-a > Rich Text .faq-rich (Answer)
```

**FAQ locations.** The "Who we are FAQs" collection has a **Location** option: "Who we are", "Contact" or "Who we are and Contact"; empty means both. Both pages' FAQ sections read the whole collection, carry a `data-location` attribute naming their page, and the script drops any question whose Location does not mention that page. The Who we are page's item gained the same hidden `.faq-loc` block. Submissions arrive in Webflow's Forms panel under "Contact" (the footer newsletter form is named "Newsletter" there); notification emails go to the addresses set in Site settings > Forms. The active field shows a yellow underline. The connector cannot set input placeholders, so the script fills each field's placeholder from its field name (Name, Email, Message).

**Headline size.** `.ctitle` is mapped in the tokens embed to the hero size variable at 1.08x, so it follows the same Webflow Variable as the other heroes.

**Phones.** Hero 110vw tall with the headline stacked at 13vw; copy above the form; form fields in one column.

## Font (updated 13 October 2026)

The full ABC Arizona Flare family replaced the variable trial font on 13 October. Site settings > Fonts holds four files under the one family name "Arizona Flare": Regular (400), Italic (400 italic), Bold (700) and Bold Italic (700 italic). The stylesheet uses weights 400 and 700 only; the semibold (575) and the slant axis the trial font offered no longer exist, so emphasis is true Bold and captions use the real Italic. The reference pages load the same four woff2 files from `assets/`, which `.gitignore` keeps out of the public repo because the font is licensed.

## Logo contraction (updated 13 October 2026)

The nav logo is two yellow blocks, one per row of the wordmark, each clipping its own copy of the logo SVG so only its row shows. When the nav sticks, each block's box contracts towards its own centre over 0.6s while the SVG stays put, so the lettering is cut off by the closing edges, and a mask on the text layer (`--fade`, animated through a registered custom property) greys the letters as the edge reaches them. The boxes land on the stepped mark's proportions (the same `--stepmask` geometry used elsewhere) and the last letters fade out as it settles. Scrolling back up plays the same motion in reverse. The box geometry is in percentages of `.logo`, so the phone size works from the same rules; the SVG's position inside each box is derived from `--logo-w`/`--logo-h`. Matches the reference clip `Breakwater-Logo-Condense.mp4`.

## Page to page (added 14 October 2026)

Moving between pages uses the browser's cross-document view transition. The head code (`webflow-1-head.html`) opts in with `@view-transition { navigation: auto }` and gives the header `view-transition-name: nav`, so the two pages crossfade and the header stays put. Those two rules have to live in the head: on a cold load the browser decides whether to run the transition before the body's stylesheet embed has been parsed, so the same rules in the stylesheet would be skipped. When the visitor came from another page of the site (checked by referrer), the head also holds the page's first frame until the end of the body has parsed (`<link rel="expect" href="#bw-foot" blocking="render">`, pointing at a hidden `#bw-foot` div that the footer custom code puts before the script), so the new page arrives complete instead of streaming in under the fade; first visits from outside paint as early as before. A page reached from another page of the site gets `html.vt` from the head script straight away (from the referrer, before any style is computed, so no transition can start from the clipped state); the `pagereveal` event then keeps the class when the browser ran a view transition and clears it when it did not. The stylesheet uses `html.vt` to show the nav links and logo blocks at once instead of wiping them in again; the hero and section motion still play as before. Chrome, Edge and Safari 18.2+ do this; other browsers load pages as they always did. The head script also adds a speculation-rules block so Chrome prerenders a page when its link is hovered, and the footer script holds a prerendered page's motion until it is actually shown (`document.prerendering` / `prerenderingchange`).

## Later on 14 October

- The nav logo and the footer logo link to the home page (`/`).
- The home hero always fills the window: `height: 100svh` (falls back to `100vh`) on every breakpoint, instead of the earlier width-based height.
- Journal intro: the dark featured card wipes in from the right (`clip-path` on `.jfeat`, released by `.journal.in`), the title's lines slide in from the centre of the screen to their place on the left (the script measures the offsets with `measureRightAligned(..., 0.5)`, the same mechanism as the section titles), and the "Featured" label, standfirst and meta fade and drift in a little later. The section is revealed on load like the others.

## Designer canvas (15 October 2026)

The canvas showed every page unstyled although the published site was right. The cause: an HTML Embed whose code contains a literal `<` inside the `<style>` block (here the `@property --fade { syntax: '<length-percentage>' }` rule) is not rendered on the Designer canvas at all, so the whole first stylesheet embed was dropped there. The `<` is now written as the CSS escape `\00003C` in the syntax string, which browsers read the same way, and the canvas styles the pages again. Keep this in mind for any future rule that needs a `<` inside an embed (there is no other one in the stylesheet today). Scripts still never run on the canvas, so the pages show their finished state there.

## Team tiles (15 October 2026)

The three tiles on the home page link to `/who-we-are#core-team`, `/who-we-are#fellows` and `/who-we-are#advisors`. On Who we are each people group section carries the matching name as a `data-anchor` attribute (not an `id`, so the browser does not jump on load); the script lands the page at the top and glides down to the group a moment later. If a group is renamed, keep the `data-anchor` value and the tile link in step.

## Home links and CMS-driven cards (15 October 2026)

- **Buttons.** "Our work & solutions" (`.cta`) links to `/what-we-do`; "More about us" (`.more`) links to `/who-we-are`.
- **Big question cards on Home** now come from the **Big Questions** collection. The collection has a new "Pin to home page" field (Yes / No): the Yes items show as the cards, lowest Order first, three at most. The grid holds one Collection List; each item is `.question > .qtext` (bound to Question) plus a hidden `.jdata` with the pin and order values. The script drops the unpinned items, splits each question into lines once the font has loaded (so the hover slide works as before) and links every card to `/what-we-do#questions`, where the big questions section carries `data-anchor="questions"` and the page glides down to it.
- **Policy agenda card on What we do** comes from the **Posts** collection. Posts have a new "Pin to What we do" field (Yes / No): the newest Yes post becomes the card and the card links to that post. The card is one Collection List (`.agenda-list`); each item is `.agenda` with the title, excerpt and meta bound to the post fields, and the script keeps only the pinned one, splits its title into wipe lines and formats the date. Change which post appears by moving the Yes to another post.

## FAQ blocks hidden (15 October 2026)

The FAQ sections on Who we are and Contact are hidden for now, not removed: in the Designer each section's Visibility is off (Element settings > Visibility), the Who we are FAQs collection and its Location field are untouched, and the reference pages carry the markup with a `hidden` attribute. To bring them back, switch the two sections visible again and remove the `hidden` attributes. The big questions on the home page and on What we do are a different collection and stay as they are.

## Who we are group intros removed (16 October 2026)

The placeholder paragraph under each people group headline (Core team, Breakwater fellows, Our advisors) is gone from the page and the reference build. The `.pgroup-intro` styles and the script's handling of it remain, so a paragraph with the classes `para pgroup-intro` placed under a group title would pick the layout and motion back up.

## Later on 16 October

- **No hairlines between stacked blocks.** The home hero words, the wave headline words and the Contact title lines each carry a 1px box-shadow above and below in their own colour, so neighbouring blocks overlap by a pixel and sub-pixel rounding can never open a gap. Where a block is wiped in with `clip-path`, the inset is `-1px` top and bottom so the overlap is not clipped away (the wave words switch the shadow colour with `--wb` when the section turns yellow).
- **Journal featured card intro, quieter.** The card no longer wipes in: it fades in while drifting left a little (`opacity` + `translateX(24px)` → none), the same move its label and standfirst make. The title lines slide in from a shorter distance: each starts with its right edge a third of the way across the card (`measureRightAligned($('.jfeat'), '.agenda-title .line', 0.33)`) and travels to the left edge, with no fade.

## Staging password (19 October 2026)

The staging site (`breakwater-initiative-website.webflow.io`) is behind Webflow's whole-site password (Site settings > General > Password protection). The password is not written down in this repo; ask Max. It covers every domain the site publishes to, so it must be switched off before the custom domain goes live. `tools/cdp.py` submits the gate itself when the `WF_PASS` environment variable holds the password.

**Switched off on 8 December 2026**, when the site went live (see "Live on breakwaterinitiative.org" below). `tools/cdp.py` runs without `WF_PASS` now.

## People social links (19 October 2026)

The People collection has three link fields: LinkedIn, Substack and X (Twitter). Each person card carries a hidden `.person-link` per network (`data-net` = linkedin, substack or x) bound to the matching field, and the pop-up has a `.modal-links` row with one `.modal-link` per network in that order. When a card opens, the script copies each URL across and hides any link whose field is empty; if all three are empty the row is hidden. Links open in a new tab.

## People order (19 October 2026)

Each person card carries a hidden `.person-order` text bound to the People collection's Order number (the field now sits below the three social links in the item editor; it was recreated there, so any old binding to it is gone). Within each group the script puts cards with an Order number first, lowest first, then the rest alphabetically by name: no numbers means the whole group is alphabetical, every number filled means the group follows the numbers exactly. On push, the core team kept its numbers (1 to 7) and the fellows and advisors had theirs cleared.

The home page people tiles stack their two title blocks with no gap, closed with the same 1px box-shadows the hero words use.

## Post image corners (19 October 2026)

Images inside a post's body get the stepped corner mask. The Posts collection has an "Image corners" option: Cut-out (the default, also what an empty value means) or Square, which the post template writes into a hidden `.pcorners` text; when it says Square the script adds `square-images` to the `.post` section and the CSS drops the mask for every image in that post. One image can go the other way: end its alt text with `#square` or `#cut` and the script moves that word onto the image as a class and strips it from the alt text. The mask lives in a `--cut` custom property on `.post-body`, so the overrides only change the property.

## Home page: people blocks and question tiles swapped (20 October 2026)

The "Meet our people" blocks read Team, Fellows and Advisors (one line each, since 4 November 2026; they were Core team, Breakwater fellows and Our advisors). They no longer carry photos: they use the Big Question card design (`.question` with a `.qtext` of preset `.qline` rows, light card, yellow wipe, mark and arrow) and still link to the three groups on Who we are. The pinned Big Questions now use the photo tile design (`.tile` with an image, title rows that slide on hover, 60% yellow wipe). The Big Questions collection has an optional "Home photo" image field, bound to the image in the home page's question list; it only matters for the three questions pinned to the home page. The question text arrives as one string, so the script splits it into `.trow > .tline` rows (and adds the arrow) each time it measures; the `.tile-title` is a normal block for that reason. The pin filter now looks for `.qs [data-slug]`, so it does not care which class the card has. Section heights moved with the card heights: `.who` is 137.6vw and `.bridge` 87.5vw; the people cards are 25vw tall (52vw on phones) and sit 1.7vw under the label.

## Legal pages (20 October 2026)

Static pages sharing one layout: Privacy policy (`/privacy-policy`) and Accessibility (`/accessibility`), both carrying the finalised copy supplied on 2 November 2026. Terms & conditions and Company setup & legals pages were built and then dropped: both are set to draft (not published) and should be deleted from the Pages panel in the Designer, which the API cannot do. Each is the header, a `.post.light-top` section holding `.post-wrap` > `.post-title` (h1), `.post-ex` (standfirst with the "last updated" date) and `.post-body` (h2 and p blocks), then the footer. They reuse the journal post styles, so there is no CSS of their own. The Privacy policy (29 October 2026) is real copy written from what the site collects: the contact and newsletter forms, Google Analytics cookies, Webflow hosting, retention periods and rights, with RF Catalytic Capital named as the responsible entity; the contact address throughout is hello@breakwaterinitiative.org. The footer's Privacy and Accessibility links point at those pages (Accessibility, `/accessibility`, is a fourth page on the same layout, added 29 October 2026); the footer paragraph under the logo reads "An action-oriented policy shop tackling AI's threat to work." with no link. `privacy.html` and `accessibility.html` are the local references.

## Accessibility pass (29 October 2026)

An axe audit (WCAG 2.1 A and AA plus best practice) on staging found no A or AA failures; the four best-practice items were fixed: every page's content between the header and the footer now sits in a `main` element (a custom-tag element in Webflow); the Journal page has a visually hidden h1 "Journal" (class `sr-only`, a native Webflow class); each form gets an aria-label from its label text at load, so the two newsletter forms on What we do are distinguishable; and the person pop-up, which already carried `role="dialog"` and `aria-modal`, now keeps Tab inside itself while open. Remaining manual checks: contrast of text over photographs, a screen reader pass over the split-line headlines, and visible labels on form fields.

## Navigation labels (2 November 2026)

The header links read Our Work (What we do page), Our People (Who we are), Our Insights (Journal) and Join Us (Contact), in the desktop bar and the phone drawer alike. The pages are named to match (Our Work, Our People, Our Insights, Join Us) and the URLs are `/work`, `/people`, `/insights` and `/contact`; the local reference files keep their old names (what-we-do.html, who-we-are.html, journal.html, contact.html). The script's category links go to `/insights?cat=…`.

## Home hero headline (2 November 2026)

The hero reads "Tackling / AI's / threat / to work" on four lines (it was five). The first word is centred and the others keep the per-line offsets in `.hero-text .word:nth-child(n)` and each slide's `data-x`, which already matched the design; the block is 4.32em tall and sits at `top: calc(50% + .4vw)`. A slide's `data-x` may still list four offsets; the fourth is ignored.

## Layout cleanup after the final copy (2 November 2026)

Max entered the final copy in the Webflow Editor; a pass over staging at 1440px and 390px found two things the longer paragraphs had broken and both are fixed in the CSS. On What we do, the small step mark under the right-hand hero paragraph was absolutely positioned at a fixed height and the longer paragraph ran into it; the mark is now drawn as the paragraph's `::after`, so it always sits 2.4vw below the last line whatever the copy length (the `.wwd-mark` element is hidden on desktop and still used on phones, where everything flows), and the hero is 2vw taller to keep it clear of the section edge. On phones, the captions tucked into the photo notches (home team photo, What we do start photo, Who we are studio photo) stacked seven narrow lines and ran up into the headline; they now sit under the photo, left-aligned to it, like the hero caption already does, and each slot reserves 48px for them. The layout scan (overflow, overlaps, aria-labels) and the axe audit were re-run on every page at both widths: no overflow, no unintended overlaps, zero axe violations.

## Spacing and size tweaks after the final copy (2 November 2026)

Home: the "Over the next decade" section is 104vw tall (was 100.1vw) so the gap under the last paragraph matches the 8.3vw above the first; the "We bridge the gap" copy and its "More about us" link are 20px, the body size the three-pronged and start copy already use (`.bridge .bridge-copy .more` needs three classes to outweigh the tokens embed's `.para, .bridge .more` rule). What we do: on desktop the step mark follows the left-hand hero paragraph (`.wwd-hero .p1::after`); on phones, where the paragraphs stack, the `.wwd-mark` element after the second paragraph is used. Who we are: the gaps between the three hero paragraphs are doubled (p2 at 88.3vw, p3 at 109.5vw, section 141.9vw tall) and the headphones photo moved with the third paragraph so its top edge stays level with it.

## Home headlines reworded and restaggered (2 November 2026)

The three staggered home headlines now read "There / is / no plan / for what's / ahead" (line offsets 13.4, 19.4, 10.7, 20 and 23.3vw, from the design; the phone stagger is 6, 16, 0, 12 and 24vw), "We are / a policy / shop / built to act" (four lines, the last highlighted) and "Expertise / from / every angle" (three lines, the first highlighted). The aria-labels match. In the headless MCP surface a plain `.line` div will not take `set_text`, and a TextBlock created with text comes in with Webflow's placeholder copy, so new lines are inserted with the WHTML builder (`<div class="line">…</div>`) beside the old ones, which are then removed. The script still pins the "ahead" baseline to the tailor photo's bottom edge and the team photo's step edge to the "built to act" baseline; the paragraphs below those headlines keep their fixed positions, so the gap under the shorter "who" headline is larger than before.

## Home headline follow-ups (2 November 2026)

"There is no plan" sits 2.1vw further left than the design's offsets (2.7vw for "for what's") because the live type runs wider than the mockup's: "no plan" now clears the photo's left edge by 3vw and "for what's" clears its lower-left step by 2.3vw. The yellow highlight on the dark headlines ("built to act", "We've made a start", the three-pronged title) is a `::after` copy of the text that fills the span's content box; with the headline's 1.08 line-height its baseline landed 9px above the real one the photos are pinned to, so the overlay has `line-height: normal`, which puts its text exactly on the span's baseline. With the four-line "We are a policy shop" headline everything under it moved up 16.4vw (two lines of 1.08 x 7.6vw): paragraphs at 41.2vw and 55.1vw, the button at 66.6vw, the question tiles at 76.6vw, section 121.2vw tall, so the gap under the headline and the padding under the tiles are what they were. The "Expertise from every angle" section is 74vw tall (was 87.5vw): the beige band, "Meet our people" and the cards moved up 13.5vw so the light area ends 6vw under the headline, matching the 6vw above it.

## Our Work headlines reworded (3 November 2026)

The three staggered Our Work headlines now read "Turning / insight / into / policy" (four lines, "insight" highlighted; offsets 9.3, 7, 21.5 and 25.3vw from the design, 2, 0, 12 and 16vw on phones), "Our / approach" (two lines, the second highlighted) and "Taking / action to / answer / the big / questions" (five lines, "big" and "questions" highlighted). The aria-labels match. The hero photo's lower-left step used to sit on the third line's baseline; the script now uses the line two above the last (`wl[wl.length - 3]`), which is "insight" here and was "oriented" before, so the rule survives a change in line count. The footer custom code was replaced with the regenerated `tools/footer.min.js`.

## Our People and Join Us headlines reworded (3 November 2026)

The Our People hero reads "Turning / big / ideas / into policy" (four lines, the last three highlighted with the full-height fill). The old right-aligned column rules are gone; the lines carry plain offsets (gutter, 12, 9.75 and 19.25vw from the design; 0, 10, 8 and 16vw on phones). The studio photo's bottom edge sits on the last line's baseline and its lower-left step on the line above, whatever the line count (`al[al.length - 1]` and `- 2`); the step's upright is no longer computed from the highlight and stays at the stylesheet's `--nx` default of 50%, which is where the design puts it. The team group title reads "Our / team". The Join Us hero reads "Let's / build / the / breakwater" (block offsets 43.4, 35.6, 37.1 and 29.25vw; 34, 22, 26 and 8vw on phones). Aria-labels match.

## Our approach slides: two-line titles and a fitted notch (3 November 2026)

The three slide titles are capped at 9.4em (about 300px) so each runs to two lines. The photo's lower-left notch no longer has a fixed height: the tab box (`.prong-tabs`) is as tall as its content, the script sets `--pn` on `.prong-slot` so the notch starts just above the tabs (the 1.4vw padding is the breathing room), and sets `--pd` to drop the box below the photo by the distance from the title's last baseline to the box's bottom edge, so that baseline sits level with the photo's bottom-right edge. Both are recomputed on resize and cleared on phones, where the tabs sit under the photo.

## Big Questions cut to three (3 November 2026)

The Big Questions collection now holds three items, all pinned to the home page, in this order: young people and the AI economy (`faq-young-people`), the jobs that sustain families (`faq-jobs-that-sustain-families`), and a moonshot program for new jobs (`faq-moonshot-for-new-jobs`). The three keep the home photos the earlier pinned questions used (welder, accountant, potter). The other six items were unpublished and deleted. The questions are far longer than before, so the home tile title is now `clamp(22px, 2.5vw, 38px)` on desktop and 7vw on phones; the tile rows still do not wrap, and the longest line, "the way deindustrialization", clears the tile's right edge by about 24px at 1440 and 14px at 390.

The arrow rides on the last row, and on hover every row slides to the title box's right edge, so a last row that is nearly full width would carry the arrow past the tile. After splitting the question the script checks the last row with its arrow against the title box and, while it does not fit, moves the last word down to a new row (which takes the arrow), so "deindustrialization did?" ends as "did? →" on its own row and "believe in the future?" as "future? →".

## Core team populated (3 November 2026)

The seven core-team items in the People collection now carry the real team, in Max's order: Molly Kinder (Founder & CEO), Gretchen Phillips (President), Palak Shah (Senior Advisor), Anmol Chaddha (Senior Director, Policy), Mayu Takeuchi (Associate), Diana Degnan (Associate) and Samuel Thorpe (Special Assistant for Economic Policy). Each has its bio as one paragraph, Order 1 to 7, and no social links (the LinkedIn, Substack and X fields are empty, so the pop-up hides its link row). The portraits are cropped to a 4:5 frame centred exactly on the face (face boxes found with the macOS Vision framework, see `tools/faces.swift`), the largest such frame the source allows, then resized to 1080 x 1350 WebP at quality 82 (57 to 96 KB each); they live in `assets/people/` and the same files are the site assets `person-<slug>.webp`. Because the files are face-centred, the card and pop-up images both crop from the centre (`object-position: 50% 50%`, previously 50% 20%). Palak Shah's portrait was replaced on 4 November 2026 with a new landscape photo, cropped the same way (site asset `person-palak-shah-2.webp`). The pop-up's image is a static Image element in Webflow and so carries its own responsive `srcset`; the script now drops that `srcset` and `sizes` before copying the card's photo across, otherwise the browser kept showing the placeholder. The fellows and advisors are still placeholders.

## Blog cleared and the first real posts added (3 November 2026)

The Posts collection now holds four items: "Our policy agenda" (still Featured and pinned to Our Work) and three Ideas posts by Molly Kinder brought over from her Substack: "Enough with the Human Claw Machine" (22 October 2026), "The Invisible Disruption" (9 June 2026) and "The “Messy Middle”" (7 May 2026). The eleven placeholder posts were unpublished and deleted. Each body is the Substack text converted to plain rich text (paragraphs, h2 section headings, lists, links, bold and italic; footnotes as superscript numbers with the notes as paragraphs at the end; Substack’s subscribe boxes, share buttons and heading anchors dropped). The twelve images were downloaded, saved as WebP at up to 1600px wide, uploaded as site assets `post-<slug>-<n>.webp` and referenced from the bodies, so nothing loads from Substack. The two chart-heavy posts use the Square image corners option so the stepped cut does not clip chart edges. The Invisible Disruption’s link to the Messy Middle now points at `/posts/the-messy-middle`.

Three Press & media posts followed (3 November 2026): "New York Times Feature" (12 October 2026), "CNN Feature" (16 June 2026) and "Platformer Feature" (9 June 2026), each a one-paragraph note with the subtext as its excerpt. They carry no link to the coverage, as none was supplied; the author is "Breakwater team".

Photo credits and chart sources sit inside the figure as `<figcaption>` (13px italic, 1.5em under the image, about half the gap a paragraph gets after a figure), not as a paragraph after it. Where Substack had a link wrapped around small superscript text, the link now sits inside the `<sup>`, so its underline follows the small text rather than being drawn at the full-size baseline below it. Post links use a 1px underline (`text-decoration-thickness`), and `sup` has `line-height: 0` so raised notes do not open up the line.

Custom embeds in a post body (a YouTube iframe pasted as a Custom embed block) fill the column: the iframe is a block at 100% width with a 16:9 `aspect-ratio`, whatever width and height attributes the embed code carries, and the embed block gets the same 2.4em margins as a figure. (4 November 2026.)

The "Field notes" category: the connector cannot edit an Option field’s choices, so the option still exists on the Category field and has to be removed in the Designer (Collection settings > Category > remove "Field notes"). Nothing uses it: no post carries it and the journal’s Field notes filter button has been removed from the page (the reference journal.html matches).

## Final photos for nine slots (4 November 2026)

The photos in `Dropbox/Work/Breakwater Initiative/01. Images/01. Core` went into their slots, as WebP at quality 82 (long edge 2400px for the full-width ones, 1600 to 1200 for the smaller slots), kept in `assets/core/`: `contact-hero` (Join Us hero), `whatwedo-hero` (Our Work hero), `whatwedo-approachscroll-1/2/3` (the Policy, R&D and Public slides, in that order), `home-meridiansystems` (the home page team photo), `home-bigquestions-2` (the Home photo of the second Big Question, set on the CMS item), `whoweare-adolina` (the headphones slot) and `whoweare-moma-fliphorizontal` (the potter slot, mirrored as the name asks). The page images were swapped on the Image elements (new asset ids), so captions, masks and the entrance motion are untouched. The home hero slides, the tailor photo, the studio photo and the "We've made a start" photo still use the earlier placeholders.

## Captions cleared; Featured image on posts (4 November 2026)

Every photo caption on the core pages is now empty but still in place: the `.cap` blocks beside the team, studio, potter, headphones and start photos, the `.fig` lines beside the home hero, the tailor photo and the Our Work hero, and the three home hero slides' `data-fig` / `data-caption` attributes (the script writes those into the hero's `.fig`, so with the attributes gone it writes nothing). To bring a caption back, type into the block in the Designer, or for the hero slides set the two attributes on the slide image again.

The Posts collection has an optional **Featured image** field (slug `featured-image`), for the Press & media section on Our Work. The three press posts carry theirs (`assets/press/`, 854 x 480 WebP): the Platformer podcast frame, the New York Times video frame and the CNN studio frame.

## Press & media on Our Work; contact hero mirrored (4 November 2026)

The "We've made a start" section on Our Work is gone, replaced by a **Press & media** section (`.press`): a small label, then three cards in a row (one column on phones), each a link block (`.pcard`) holding the post's Featured image in a 16:9 box (`.pcard-pic`), its title (`.pcard-title wipe`, so the yellow highlight wipes across it on hover, as the design shows on the middle card) and its excerpt (`.pcard-ex`). It is a Collection List of Posts (limit 100) bound to the Featured image, Name, Excerpt and Slug fields, with the category and date in a hidden `.jdata` block; the script keeps only the three newest posts in the Press & media category, newest first, sets each card's link to `/posts/<slug>`, and hides the whole section if there are none. A post without a featured image shows an empty dark box in that slot. The cards show the post titles. The three press posts were renamed to the outlet names on 4 November 2026 ("New York Times", "CNN", "Platformer", slugs `new-york-times`, `cnn`, `platformer`), so the cards match the design; every link to them is built from the slug (press cards, Insights rows, Read more), so nothing else needed changing, and the old `-feature` URLs no longer resolve. The `.start` CSS and the script's start-section alignment are still in the files in case the section comes back.

The contact page hero (`.chero-img img`) is mirrored horizontally with `transform: scaleX(-1)` in the CSS; the asset itself is unchanged.

## Our People hero photo (4 November 2026)

The Our People hero's studio slot (`.slot-studio`, the big photo beside "Turning big ideas into policy") now shows the meeting-room photo supplied in chat, saved as `assets/core/people-hero.webp` (2400 x 1601 WebP, quality 82) and swapped on the Image element (asset `6aeb380b1d652bdc8b4d202f`), so the caption slot, stepped mask and entrance motion are untouched. The slot is landscape and crops with `object-position: 50% 25%`, which keeps the two people at the table in view; the blurred figure at the right edge falls mostly under the top-right cut. The earlier studio placeholder (`assets/wwa-hero-studio.webp`) is no longer used.

## Eilis Klein joins the core team; placeholder for people without a photo (4 November 2026)

Eilis Klein (Special Assistant to the CEO) is the eighth core-team item in the People collection, Order 8, with the bio supplied in chat and no social links. She has no portrait yet: the People collection's **Photo** field is now optional, and a person with no photo shows the grey stepped placeholder (`assets/person-placeholder-step.webp`, site asset `person-placeholder-step.webp`, 1600 x 1600 WebP) on the card and in the pop-up. The script does this (`PERSON_FALLBACK` near the top of the footer code): a card whose image has no source, or which Webflow has marked empty, gets the placeholder's URL instead, so adding a photo to the item later replaces it with nothing else to change. To change the placeholder, upload a new asset and put its URL in `PERSON_FALLBACK`.

## "Our policy agenda" post removed; empty slots hide themselves (4 November 2026)

The placeholder post "Our policy agenda" is unpublished and deleted, so two slots are empty: the agenda card under Our approach on Our Work (the post with Pin to What we do = Yes) and the Featured card at the top of Insights (the newest post with Featured = Yes). Both already hid themselves when nothing qualified; now nothing is left behind either. On Our Work the whole Collection List goes (`display: none`; the script finds it from the card, as the Webflow list carries no class of its own), taking the card's top margin with it, so the section ends after the three tabs' paragraphs with its usual bottom padding. On Insights the card and its label go and the script zeroes the filter row's top margin, so the category filters sit straight under the page's top padding. Marking a post Pinned or Featured again brings the slot back on the next load with nothing else to change. The reference pages no longer carry the sample agenda post.

## Launch checklist items (4 November 2026)

- The phone drawer's first link reads **Home** and goes to the home page (it was "Why we exist" linking nowhere).
- The CMS link blocks that the script fills (the Insights rows, the post page's Read more rows, the press cards and the agenda card on Our Work) are set to Collection page > Current Post in the Designer (the connector's collection-page link mode only writes a literal slug, so this was done by hand), so the published HTML carries the real `/posts/<slug>` URL on every one. The script sets the same URL from the hidden slug, so visitors see no difference; the change is for crawlers.
- Home's page title is "Breakwater Initiative". The post template's title and description are bound to the post's Title and Excerpt.
- The People, Big Questions, FAQs and Authors collection templates cannot be drafted through the API; their item pages all return 404 on staging anyway, and each template carries `<meta name="robots" content="noindex">` in its page head code as a safeguard. Deleting the Authors collection (and so its template) is a Designer job, as is deleting the Field notes option on Posts.
- The site head code preloads the Regular and Bold font files (`webflow-1-head.html` mirrors it); they are the two weights every page uses above the fold. Italic is not preloaded.
- The sitemap is still not generated: that is the Auto-generate sitemap toggle in Site settings > SEO, which the API cannot reach. Every static page is flagged for inclusion.

## Home: boardroom photo in the second slot (4 November 2026)

The home page's second photo slot (`.slot-tailor`, beside "There is no plan for what's ahead") now shows the empty boardroom photo supplied in chat, saved as `assets/core/home-boardroom.webp` (2400 x 1602 WebP, quality 82) and swapped on the Image element, so the mask, caption slot and entrance motion are untouched. The slot is squarer than the photo (about 1.22:1 against 1.5:1) and crops with `object-position: 50% 30%`, which keeps the figure at the window in view. The tailor placeholder (`assets/photo-tailor.jpg`) is no longer used; of the original placeholders only the home hero slides remain.

## Meta descriptions, share image and favicon (4 November 2026)

Home, Our Work, Our People, Our Insights and Join Us have meta descriptions written from their own copy (Privacy policy and Accessibility already had theirs; posts take the Excerpt). Every page, the post template included, uses `assets/og-breakwater.png` (the logo on dark, 1200 x 630; site asset `og-breakwater.png`) as its Open Graph image, with the share title and description copied from the SEO fields, so a post shares with its own title and excerpt. There is no site-wide default share image setting in the API, so a new static page needs the image set on it. The favicon and webclip were uploaded in Site settings > General (the API cannot set them); the mark is also saved as `assets/favicon-breakwater.png` (128 px).

## Lighthouse pass and lighter home tiles (4 November 2026)

Lighthouse 12 was run from the terminal through the password gate (`tools/cdp.py` hands over the `wf_auth` cookie; see LAUNCH-CHECKLIST.md for the numbers). The static photos, heroes included, already serve Webflow's responsive variants (srcset and sizes), and the first home hero slide and the Our Work, Our People and Join Us heroes now load eagerly (Image settings > Load > Eager in the Designer; the connector cannot set it). CMS-bound images get no variants from Webflow, so the three pinned Big Questions' Home photos were re-saved at 1000 px wide (`assets/questions/`, WebP quality 82, 27 to 191 KB from 119 to 264 KB) for their 350 to 480 px tiles. Images added to the CMS later should be uploaded at about twice their display width. The people portraits stay at 1080 px, which a retina phone needs for a 430 px card.

## Team social links, Bluesky, and Molly's title (6 November 2026)

Molly Kinder's role reads "CEO". The eight core team members have their social links: LinkedIn for all eight, Substack and X for Molly, X and Bluesky for Samuel Thorpe. Bluesky is new: the People collection has a **Bluesky** link field (below Order in the item editor), each of the three person card templates carries a fourth hidden `.person-link` (`data-net="bluesky"`) bound to it, and the pop-up's `.modal-links` row has a fourth `.modal-link` after X. The script already matches links by `data-net`, so nothing in the footer code changed: the pop-up shows LinkedIn, Substack, X and Bluesky in that order and hides any a person has not got.

## Copy edits from Breakwater (6 November 2026)

Three wording changes from the client's copy review. Home, second module, bottom right paragraph (`.para .p3`): "To most people, AI feels like an unstoppable wave, coming for jobs, livelihoods and purpose. This keeps policymakers up at night, and the experts who are diagnosing the problem are all searching for an answer. It's time to act." The email's wording had a doubled phrase ("This keeps policymakers this keeps up at night"), set here as the evident intent. Our Work, second Big Question (CMS, Answer field): "Administrative and back office jobs are the factory floor of today's economy, and they are disappearing without headlines. We're tracking this invisible disruption and developing policy and solutions to protect these workers and their families." Molly Kinder's bio (CMS): "led research on how AI is transforming work" now reads "led work on".

## Team portraits: new photos for Anmol and Mayu, every head the same size (17 November 2026)

The client noticed the heads in the team grid were different sizes (the old crops took the largest frame each photo allowed, so the head filled anywhere from 19% to 31% of the frame width). All seven portraits were re-cut from the photographer's originals (Dropbox, `01. Images/Staff-Team-Portraits/`) to one head size, and two people have new photos:

| Person | Source photo |
| --- | --- |
| Molly Kinder | 20261022-BWIStaff-2664.jpg |
| Gretchen Phillips | 20261022-BWIStaff-0292.jpg |
| Palak Shah | 20261022-BWIStaff-0555.jpg |
| Anmol Chaddha | 20261022-BWIStaff-2046.jpg (new) |
| Mayu Takeuchi | 20261022-BWIStaff-0976.jpg (new) |
| Diana Degnan | 20261022-BWIStaff-2257.jpg |
| Samuel Thorpe | 20261022-BWIStaff-1670.jpg |

The rule, kept in `tools/portraits.py` (face box and landmarks from `tools/face-landmarks.swift`, macOS Vision): the head measure is the mean of the face box width and the eye-to-chin distance / 0.708, and the 4:5 frame is that measure / 0.315 wide, so every face is about 340 px across in the 1080 x 1350 file. The frame is centred on the face horizontally and sits 0.15 head measures above the face box centre, which puts the whole head (hair included) in the middle band the cards show and stops hair being clipped at the card's top edge. 0.315 is as loose as the photos allow: Mayu's and Palak's landscape shots have little room above the head. Where the frame runs past the top of the photo, the out-of-focus background is stretched upward and softened to fill it: Mayu (top 17% of the file), Palak (3.5%) and Diana (1.3%). None of that shows in the cards, only at the top of the pop-up photo. Files are WebP quality 82, 59 to 134 KB, in `assets/people/` under the same names. A new person's portrait should go through the same script so the head matches.

Molly's and Palak's heads were then taken down a further 10% at Max's request (they still read as bigger than the rest, mostly hair and glasses): their head measure is scaled by 1.1 in the script's tweaks (`"s": 1.1`), which also raises Palak's extended background to the top 8% of her file. Their site assets are `person-molly-kinder-v4.webp` and `person-palak-shah-v4.webp`.

**Webflow:** the seven files are site assets `person-<slug>-v3.webp`, set on the seven core team People items' Photo fields (alt text is the person's name) and published to staging on 17 November 2026. The superseded portrait assets (both 3 November sets of `person-<slug>.webp`, `person-palak-shah-2.webp`, and the `-v3` files for Molly and Palak, 17 in all) were deleted from the asset panel the same day; the People items keep their own CMS copies of the current photos.

## Fellows and advisors populated (26 November 2026)

The placeholder fellows and advisors are replaced by the real people from Breakwater's sheet (`Fellow_Advisor bios.xlsx` in Dropbox, `01. Images/Fellows + Advisors/`). Anyone marked TBC was left out, as asked.

| Group | In, in sheet order | Left out |
| --- | --- | --- |
| Breakwater fellows (10) | Asad Ramzanali, Sam Manning, Ioana Marinescu, Rachel Lipson, Brad Littlejohn (Senior Fellows); Bharat Chandar, Will Raderman, Sam Hiner, Devesh Kodnani, Mary Olson (Fellows) | Stephanie Bell (TBC, no bio) |
| Our advisors (8) | Michael Toscano, Ganesh Sitaraman, Oren Cass, Roy Bahat, Mike Kubzansky, Don Gips, Elizabeth Wilkins, Sam Hammond | The seven names prefixed TBC, and Sayash Kapoor (not marked TBC, but the sheet says his confirmation is being checked and he has no bio or photo) |

**CMS.** The sixteen placeholder items were reused (Fellow 1 to 10 became the fellows; Advisor 1 to 4 and Fellow 11 and 12 became advisors one to six) and two items were created for Elizabeth Wilkins and Sam Hammond, so nothing was deleted. Role is the sheet's title ("Senior Fellow", "Fellow", "Advisor"), Order follows the sheet, and the placeholder LinkedIn URLs were cleared, so the pop-ups show no link row until real links are supplied.

**Bios** are the sheet's text, one `<p>` per paragraph, with straight quotes and apostrophes made curly and only these mechanical fixes: a stray space before a comma (Asad), "and, and" (Ioana), "from regions from that" (Rachel), a double full stop (Elizabeth), double spaces and "served in the White House during as Chief" (Don Gips, "during" dropped). Roy Bahat's "[Going to Work] conference" is as supplied, brackets included. Several bios run well past the 80 to 120 words Breakwater asked for (Roy Bahat 307, Oren Cass 300, Don Gips 270, Ioana Marinescu 217, Rachel Lipson 192): the pop-up scrolls, and on a tall screen it grows to full height, which crops the photo tighter. *(No longer: the pop-up's height is capped from 30 November, see below.)*

**Photos.** The supplied headshots are much tighter than the team portraits, so they could not be cut to the team's 4:5 frame. Each is a **1080 x 1080** file with the head at the team size (same measure, 0.315 of the width, same centring), so the cards match the core team exactly; the pop-up, which shows the full height of the file, frames these people a little closer than the team. Where the frame runs past the photo, the background is extended: sides mirrored and softened, the top mirrored with the head painted out first and softened, the bottom stretched slightly. That is in `tools/portraits-square.py` (person mask by GrabCut from the face box; `"ell": 1` for low-contrast hair). Most photos needed 15 to 21% of the height added above the head; it shows only in the pop-up, never in the cards. Files are WebP quality 82, 26 to 87 KB, in `assets/people/` and as site assets `person-<slug>.webp`. Low-resolution sources, enlarged to fit: Don Gips (500 px), Elizabeth Wilkins (600 px), Ganesh Sitaraman, Sam Hiner and Will Raderman.

**Photos that needed a decision:**

- Rachel Lipson: no photo in the folder.
- Bharat Chandar (added 27 November): Max confirmed that `Bharat Ramamurti headshot.jpg` is Bharat Chandar despite its file name, so it went through `tools/portraits-square.py` like the others (`person-bharat-chandar.webp`).
- Mike Kubzansky (added 27 November, "add it anyway"): `Mike K.png` is an 800 px crop tight to the face in front of a sponsor wall, so the common head size needs a frame nearly twice the photo's width. `tools/portrait-mike-kubzansky.py` paints out the wall's logos and the other person's hair at the corner, continues the plain backdrop on every side and draws the shoulders and jacket on below the collar. The card shows only his real head and collar against a clean backdrop; in the pop-up the bottom fifth (the jacket) and the top quarter are made up. A wider original would replace all of that.

## Fellows and advisors: square cards, photos with no background added (30 November 2026)

The extended backgrounds described above are gone. Max found them messy (the mirrored sides duplicated shoulders; a cleaner fill was tried and rejected), so the photos are now cut straight from the supplied headshots and the cards changed shape to hold them. *This supersedes the "Photos" paragraph above and the made-up areas of Mike Kubzansky's portrait.*

**Cards.** In the two four-column grids (`.pgrid.cols-4`, fellows and advisors) the photo is **square** instead of 1.78:1, so a tight headshot fits whole. The notch keeps the size it has on the team's cards. The core team's cards (`.pgrid.cols-3`) are unchanged. On phones the same rule applies to the two-column layout.

**Photos.** `tools/portraits-nofill.py` cuts each file from the source with nothing added: 1080 px wide and 1080 to 1350 px tall. The head is 0.45 of the width on every file (Roy Bahat 0.475, the most his photo allows), which on screen is about the size of the core team's heads, because these cards are narrower. The eye line sits 0.43 of the width from the top where the photo has the headroom (0.38 to 0.40 on Brad Littlejohn, Sam Manning, Elizabeth Wilkins, Oren Cass, Sam Hammond, Will Raderman and Don Gips, whose photos are cut close above the hair). Below the square, the file carries on down for as much of the shoulders as the photo has, up to 4:5. The **card shows the top square** of the file (`object-position: 50% 0`); the **pop-up shows its full height**. The hair line comes from a person matte (`tools/person-matte.swift`, Apple's Vision framework). Files are WebP quality 82, 28 to 139 KB (1.3 MB for the seventeen, up from 0.8 MB: they are taller and all of it is real detail), in `assets/people/` under the same names and as site assets `person-<slug>-v2.webp`. The seventeen earlier site assets (`person-<slug>.webp`) were deleted from the asset panel the same day, at Max's request.

- Mike Kubzansky: cut from the 27 November portrait, not from `Mike K.png`, which is too tight even for this frame. At this head size the crop takes in his real head and collar and very little else; the file is kept square so the drawn-on jacket stays out of the pop-up as far as possible. A wider original would still be better.
- Low-resolution sources are enlarged more than before, because the head is bigger in the frame: Don Gips 2.3x, Elizabeth Wilkins and Ganesh Sitaraman 1.8x, Sam Hiner 1.6x, Will Raderman 1.5x, Roy Bahat and Mike Kubzansky 1.4x. They are soft on a retina screen.

**Pop-up.** Two rules, set the same day. *Height, all three groups (Max's request):* on desktop the panel is never taller than the photo column at a 0.64 frame (626 px on a 1440 px screen, 834 px at 1920), so a long bio scrolls inside the panel sooner, the photo always fills its column with nothing under it, and it is no longer enlarged on tall screens. Short bios are unaffected, and so are phones. This also ends the tighter crop that long bios used to cause in the team's pop-ups. *Fellows and advisors on phones:* their photos are closer on the face than the team's, so the photo band is 86vw tall and shows the top of the file, which keeps the whole head in it.

**Where it lives.** The styles are in the **Our People page's own head code** and a short script in its **footer code** (Page settings > Custom code), both mirrored in `who-we-are.html`. The script adds `.sq` to the pop-up while it shows someone from a four-column grid (found by the name in the pop-up); the styles hang off `.pgrid.cols-4`, `.modal .modal-panel` and `.modal.sq`. The site-wide styles and script are unchanged.

**Adding a fellow or an advisor later.** Upload a photo about 1080 px wide, square or taller (up to 4:5), with the head about 45% of the width and the eyes about 43% of the width down from the top; or drop the headshot in `src/` and run the three steps at the top of `tools/portraits-nofill.py`.

## Home page photos from the Buffalo and DC shoot; sharper People hero (26 November 2026)

Breakwater's picks from `01. Images/Buffalo-and-DC-worker-portraits/` replace the placeholder photos on the home page. All are WebP cut from the photographer's originals; the files are in `assets/home/` and `assets/questions/` and are site assets under the same names.

**Hero** (three Image elements in `.hero-img`, in this order). *Replaced on 27 November: the three photos of 26 November (1474, 1876, 2132) gave way to Max's own selection and layout, below.*

Max supplied three treated photos and a desktop mock-up of each (1440 x 780) showing where the photo sits and how the headline steps around it. The files are cut from his full-size treated exports (4096 px), not from the photographer's folder; each keeps the photo's full height and is cropped at the sides to the mock-up's width plus 80 px on the left, because the hero's image box is 80 px wider than the screen and starts 80 px off its left edge. On staging at 1440 x 780 the photos land where the mock-ups put them.

| Slide | Source (treated) | Site asset | data-x | data-x1 | data-pos | data-pos-m | data-zoom-m |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 20261112-BWIBuffalo-1474 | `hero-welder-1474.webp` | `-3.04,-0.83,-10.03` | `2.76` | `40% 13.3%` | `28% 50%` | `1.08` |
| 2 | 20261111-BWIBuffalo-0151 | `hero-buffalo-0151.webp` | `-8.24,-11.66,-6.14` | `-5.58` | `67% 93%` | `73% 50%` | `1.4 top` |
| 3 | 20261023-BWIElisa-0839 | `hero-ceramicist-0839.webp` | `-6.84,-8.05,-4.33` | `1.38` | `36% 44.9%` | `23% 50%` | `1.15` |

- **Headline.** Laid out from Max's second set of mock-ups (27 November), which carry the site's four-line headline "Tackling / AI's / threat / to work" over each photo. Every line sits where the mock-up has it, measured at 1440 x 780 and matched on the text itself (the centre of each line), not on the box edges: the mock-up's boxes hug the words, while the site's keep their .14em side padding, so each box runs about 0.85vw past the mock-up's on either side. `data-x` holds the offsets of lines 2 to 4 and `data-x1` the offset of the first line, both in vw from the centre and both applied while that photo shows. (The first set of mock-ups carried the old five-line headline; the offsets taken from it, with "Tackling" anchored away from each face, are superseded.) On phones the same `data-x` values are scaled and clamped to the gutters by the site script; the lines moved by a few pixels and still clear each face.
- **`data-pos`'s second value** puts the vertical crop where the mock-up has it; on a taller or shorter window the photo keeps its width and shows more or less above and below that point.
- **Phones.** `data-pos-m` is the crop anchor on phones and `data-zoom-m` the zoom: a plain number pins the enlarged photo to the bottom edge, which lifts a face above the headline (slides 1 and 3); `1.4 top` pins it to the top edge, which drops the face below the headline (slide 2, whose face sits too low in the photo to be lifted clear).
- `data-x1`, `data-pos-m` and `data-zoom-m` are read by the short script in the **Home page's own footer code** (Page settings > Custom code > Before </body> tag), mirrored at the end of `reference.html`; the site-wide script is unchanged and still reads `data-x` and `data-pos`.
- No captions: the mock-ups' captions are the old placeholders, and the hero Images carry no `data-caption`.
- **Gradient behind the navigation** (27 November, Max's request). A faint black gradient runs down from the top edge of the hero: 32% black at the top, easing to nothing over `clamp(120px, 24vh, 220px)`. It is `.hero-img::after`, so it fades in with the photos, sits above them and below the headline, and needs no extra element. The rule lives in the **Home page's own head code** (Page settings > Custom code > Inside <head> tag), mirrored in the head of `reference.html`; the site-wide styles are unchanged. To make it stronger or weaker, change the first alpha value (and the ones after it in proportion).
- **The same gradient on Join Us** (27 November). The Join Us hero carries the identical rule on `.chero-img::after`, in the **Join Us page's own head code** and mirrored in the head of `contact.html`. Keep the two in step if the strength changes.

**"A policy shop built to act"** (`.slot-team`): 20261112-BWIBuffalo-1765 with the left 16% removed, 2000 px wide, so the stepped mask's cut-out corner at the top right misses his head.

**Three questions** (Big Questions, Home photo field): 1000 px wide portrait crops to suit the 3:4 tiles, with the faces in the top half because the question text covers the bottom half.

| Question | Source | Alt text |
| --- | --- | --- |
| Young people | 20261112-BWIBuffalo-1633 | A young machinist checking a part beside a CNC machine |
| Jobs that sustain families | 20261111-BWIBuffalo-0879 | Two women embracing in front of buffalo sculptures |
| Moonshot | 20261023-BWIElisa-0903 | A ceramicist holding a piece of work in a pottery studio |

**Our People hero.** The photo is unchanged (20261022-BWIStaff-1371) but looked soft because the first version was made from a small copy pasted into chat. It is now exported from the original at 3200 px wide (`assets/core/people-hero.webp`, site asset `people-hero-v2.webp`), about three times as sharp by edge contrast at the same size.

**Designer follow-ups (done 26 November for that day's images; the three hero images of 27 November need the same again).** Images uploaded through the connector get no responsive variants until Webflow generates them in the Designer (Cmd+Shift+I on the page, then publish), and the connector cannot set an image's loading. Max regenerated the variants on Home and Our People and set the hero slides to Eager; staging now serves a 500 to 2600 px srcset for the hero and policy-shop photos and up to 3200 px for the People hero. Lighthouse numbers are in LAUNCH-CHECKLIST.md.

## 404 page (27 November 2026)

Built from Max's design: a light section with "Sorry, / that page / doesn't / exist" at headline size on the left, and on the right the line "Use the navigation above, or visit our home page to find out why we exist." with a dark "Why we exist" link to Home (yellow wipe on hover), followed by the Wave CTA and the footer. The header, Wave CTA and footer are the site's components, so they carry today's labels and copy rather than the older ones in the mock-up.

- **Component: Not found** (group Breakwater). A `main.nf.light-top` holding a Code Embed with the section's own CSS, the headline (`.nf-title.sec-title`, four `.line` blocks, marked as the page's level 1 heading) and `.nf-copy` (a `.para` and the link `.nf-link.wipe`). The headline uses the shared `.sec-title` and `.line` styles, so it slides in like every other headline. The classes `nf`, `nf-title`, `nf-copy` and `nf-link` are empty in the Style panel, like the rest of the site's classes.
- **Its CSS lives in the component's Code Embed**, not in the main stylesheet embeds, so nothing else had to be republished. The same rules are in a `<style>` block in `404.html`; if they are ever folded into `breakwater.css`, delete the embed. One rule, `.nf > .w-embed { display: none }`, is there because Webflow wraps an embed in a box that would otherwise take the first cell of the section's two-column grid.
- **Working page.** Webflow's connector cannot see or create utility pages, and the site has no 404 page of its own yet (a missing URL shows Webflow's built-in page). So the design was assembled on an ordinary page, **Page not found** (`/page-not-found`, noindex in its head code), and checked there on staging: at 1453 px wide it matches the mock-up to the pixel (section 670 px tall, copy at 747 px from the left). On phones the copy stacks under the headline.
- **Finished 27 November.** Max placed the five components on the 404 utility page (Pages > Utility pages > 404: Breakwater styles, Site header, Not found, Wave CTA, Footer; title "Page not found") and deleted the working page. Missing URLs on staging now return status 404 with this page, and the working page is gone from the sitemap. The component's root was then given the `main` tag, so the 404 page has a main landmark like the others.
- Reference: `404.html`.

## Phone spacing fixes (30 November 2026)

Three corrections from Max's review on a phone, all in the new third styles embed (`Breakwater styles` component; source: the "Later fixes" section at the end of `breakwater.css`). They apply at 767 px and below; desktop is untouched.

| Where | Before | Now |
| --- | --- | --- |
| Home, "There is no plan for what's ahead" | The headline was pulled up over the photo's lower edge (first line's baseline on the photo's bottom edge) | The headline sits under the photo with a 12vw gap, the gap every other photo on the page has |
| Home, under the "policy shop" photo | 12vw + 48 px before "Independent of industry..." | 12vw |
| Our People, under the hero photo | 8vw + 48 px before "Our team is built for this moment..." | 10vw, the same as under that paragraph |

The 48 px in the last two was room for a caption under the photo on phones. The captions have been empty since 4 November; if one comes back on either photo, it will need that room again (add 48 px to the same rule). On Home the script still measures the old overlap and sets `--ov` on the headline; nothing reads it now.

## Headline highlights no longer cover letter tails (30 November 2026)

A highlight's yellow fill is taller than its line of type, and the lines of a headline painted in reading order, so each fill covered the tails of the letters on the line above it: the g of "the big" over "questions" and of "Turning" over "insight" on Our Work (about 0.13 of the type size, 7 px on a phone and up to 15 px on desktop), and the p of "shop" over "built to act" on Home (about 0.09).

Now every `.line` paints above the lines after it (`position: relative` and a `z-index` that counts down from the first line), so the tails sit on top of the fill below. A fill never reaches the letters on the line under it (measured clearance 0.05 to 0.16 of the type size on every headline), so nothing is covered the other way. All screen sizes; in the third styles embed with the phone fixes above.

- On the dark "policy shop" headline the tail of the p is light type over the yellow fill, so it reads faintly. It was hidden before.
- Headlines with more than six lines would need the count extending (`.line:nth-child(7)` and so on); none has more than five today.

## Our Insights search field on phones (30 November 2026)

At 767 px and below, where the search drops to its own full-width row and the posts go to one column, the search field (`.jsearch-input`) takes the look of the contact form's fields (`.cfield`): 56 px tall, 18 px side padding, the `#E7E1DB` fill, a 1 px dark underline, 16 px type and the darker placeholder; in use the fill goes to beige and the underline to yellow. From 768 px up it keeps the plain underlined field in the filter row. In the third styles embed. If the contact fields' look changes, change this rule with them.

## Footer social links and structured data (2 December 2026)

**Footer.** The Footer component's LinkedIn and X links, placeholders until now, point to Breakwater's profiles, and an Instagram link is added after them (same `wipe` class). All three open in a new tab.

| Link | Address |
| --- | --- |
| LinkedIn | `https://www.linkedin.com/company/146755859` |
| X | `https://x.com/breakwaterintv` |
| Instagram | `https://www.instagram.com/breakwaterintv/` |

**Structured data** (schema.org JSON-LD, for search engines; nothing a visitor sees).

- **Home**: `Organization` (name, address, logo, description, and the three profiles above as `sameAs`) and `WebSite` (the site's name, published by the organisation). In the **Home page's footer code**, after the hero script.
- **Posts**: `Article` on every post, in the **Posts template's footer code**. Headline, excerpt, date, author, category and the first image in the body are read from the page. An author containing "Breakwater" or "team" is given as the organisation; anyone else as a person. Press posts have no image in the body, so theirs carries none.

Both are written by a short script, not typed out as fixed JSON, for two reasons: the address is taken from wherever the page is served, so staging and the live domain are both right without an edit at launch; and post titles with quotation marks cannot break the data. Google reads structured data added this way. The logo is the site's 180 px touch icon. Mirrored at the end of `reference.html` and `post.html`.

**If a profile address changes**, change it in two places: the link in the Footer component, and the `sameAs` list in the Home page's footer code.

## Client amends of 1 December and photo resolution (2 December 2026)

From Breakwater's feedback document (`Final website feedback_vDec1`) and Max's notes.

**Copy.**

- Home: first paragraph ("Whole job categories could be eliminated, and others transformed beyond recognition."); "To many people, AI feels like an unstoppable wave".
- Our Work hero: left paragraph now opens "Independent of political affiliation"; the right paragraph already had the requested wording.
- Our Work approach slides: Policy (both paragraphs), R&D (second paragraph), and the third tab is now **People** (was Public) with both paragraphs rewritten. Slide titles unchanged.
- Our People: paragraphs two and three reworded as supplied.
- Big Questions (CMS): answers to questions 1 and 2 replaced; a new question 3, "How fast should AI change work? And who decides?" (not pinned to Home, no photo); the moonshot question is now question 4, "What would an Apollo program for good jobs look like?", with a new answer. One typo fixed in the supplied text: "first-of-their kind" to "first-of-their-kind". Home still shows three cards: questions 1, 2 and 4.
- The Big Questions list on Our Work had no sort and showed items newest first, which matched the order only by accident; it now sorts by **Order**, ascending.

**Our People header.** "Expertise / from / every angle", "Expertise" highlighted, as on Home (was "Turning / big / ideas / into policy"). The block starts one line lower so the hero photo keeps its height; "Expertise" laps 2.6vw over the photo's left edge with the highlight on top. Styles in the third embed.

**People.**

- Advisors now sit above fellows; the two groups' backgrounds are swapped so the three still alternate. The Home tiles still read Team, Fellows, Advisors.
- Order within each group (the Order field): advisors alphabetical by first name; senior fellows alphabetical by first name, then fellows alphabetical by first name. The team keeps its seniority order.
- New team members, no photos supplied (placeholder shown): **Becky Lee**, Director, Early Career Lab (placed fifth, after Anmol Chaddha) and **Marie Revers**, Manager, Operations (sixth). Their position in the order is a judgement by title.
- New fellow **Kyla Scanlon**, role "Fellow", no photo; the bio field is required, so it reads "Bio coming soon." until hers arrives.

**Home photo.** The "policy shop" slot now shows 20261111-BWIBuffalo-0319 (`policy-shop-buffalo-0319.webp`, 2800 px, full frame), replacing 1765.

**Narrow desktop windows.** The "Expertise from every angle" paragraph and the approach slides' titles and paragraphs had fixed pixel sizes inside layouts that scale with the window. In a half-screen browser the paragraph ran up under the section above and the slide titles wrapped to three lines over the copy. From 768 px to 1440 px they now scale with the window (unchanged at 1440 and above), and below 1200 px the Home paragraph runs out to the right gutter. Third embed.

**Categories in title case.** First done with `text-transform: capitalize` in the third embed; replaced later the same day by renaming the category itself (see "Follow-ups of 2 December" below). The Our Work section label is retyped "Press & Media".

**Photo resolution.** Every image on Home, Our Work, Our People, Our Insights, Join Us and the three long posts was measured against the size it is drawn at, on a retina laptop (1440 px at 2x), a large monitor (2560 px) and a phone (390 px at 3x).

| Photo | Was | Now | Source |
| --- | --- | --- | --- |
| Home hero, three slides | 2880 px wide | 3891, 3428 and 3445 px (native size of Max's treated files) | `~/Downloads`, treated PNGs |
| Home boardroom | 2400 | 3200 | stock, 8368 px |
| Home policy shop | 2000 (1765) | 2800 (0319) | shoot, 8192 px |
| Our Work hero | 2000 | 2923 (all the stock file has) | `01. Core/whatwedo-hero.jpg` |
| Our Work approach, three slides | 2400 | 2925, 3008 and 2924 (all the stock files have) | `01. Core/whatwedo-approachscroll-*.jpg` |
| Join Us hero | 2400 | 2925 (all the stock file has) | `01. Core/contact-hero.jpg` |
| Our People hero | 3200 | 4096 | shoot, 8192 px |
| Our People potter, headphones | 1200 | 2000, 1950 | stock |

- Site assets carry `-hi` in their names (`hero-welder-1474-hi.webp` and so on); the local files keep their old names. The earlier assets are still in the asset panel, unused.
- **Responsive variants.** Assets uploaded through the connector have no smaller variants until they are regenerated in the Designer (Cmd+Shift+I on Home, Our Work, Our People and Join Us, then publish). Max regenerated them on 2 December and staging was published after: all thirteen photos carry a 500 to 2600 px srcset (to 3200 px for the Home hero slides and the People hero), where before every screen downloaded the full files (about 2.4 MB of photos on Home). On a 1440 px retina laptop the three Our Work approach slides and the Join Us hero are still served as the full files (135 to 442 KB), because they are drawn wider than the largest variant. Lighthouse numbers are in LAUNCH-CHECKLIST.md.
- Not changed, and why: the six images inside "The Messy Middle" (four) and "The Invisible Disruption" (two) that are enlarged 1.3 to 3.8 times are already the full size of the files on Molly's Substack (405 x 636, 750 x 830, 937 x 253, 1012 x 676, 936 x 687, 1197 x 785); only her original charts would be sharper. The press cards (854 px) and the portraits (1080 px) are at or near their drawn size.
- On phones the Home hero photos are drawn from a tall slice of a wide photo and are enlarged about 2.3 to 2.8 times on a 3x screen, because the browser picks the file by the width of the screen. Serving bigger files there would add roughly 0.7 MB to the phone page; left as it is.

## Follow-ups of 2 December (2 December 2026)

**Our People hero photo moved right.** "Expertise" ends 28.1vw in (the highlight box included) and the photo used to start at 25.5vw, so the word ran over the photo's left edge. From 768 px up the photo now starts at 30vw and is 67.3vw wide (it was 71.8vw): its right edge has not moved, so it is 4.5vw narrower and loses a little off each side of the crop. The gap to the word is 1.9vw up to about 1570 px wide, and grows above that as the headline reaches its 96 px cap. The stepped mask keeps its proportions. Phones are unchanged (the layout stacks there). Third embed: `.wwa-hero .slot-studio`.

**Our People hero paragraphs in narrow windows.** Found while checking the above: from 768 px to about 880 px wide (an upright iPad included) the second paragraph ran into the third and into the headphones photo, because the paragraphs stayed at 18 px while their positions shrank with the window. From 768 to 923 px they now scale with the window (15 px at 768); at 924 px and up nothing changes. Third embed: `.wwa-hero .para`.

**Home people tiles.** Now Team, Advisors, Fellows, the order of the groups on Our People. The Advisors link block was moved ahead of Fellows; the links are unchanged.

**Home "policy shop" photo.** In photo 0319 the woman sat low: her eyes were almost half-way down the frame and her shoulders were behind the lower-left step of the mask. The same file is now anchored to its bottom edge and enlarged 7.5% from there (`object-position: 50% 100%; scale: 1.075; transform-origin: 50% 100%` on `.who .slot-team img`, third embed), which puts her eyes a third of the way down on desktop and phones. No new asset, so the responsive variants made that morning still apply.

**"Press & Media".** The `text-transform: capitalize` rule is gone from the third embed; Max renames the option in the CMS (Posts > Category > "Press & media" to "Press & Media"). The Insights filter button is retyped "Press & Media" with `data-cat="Press & Media"`. The site script compares a button's `data-cat` with each post's category letter for letter, so a small Code Embed, last in the `.journal` section on Our Insights, gives each button the exact spelling its category has in the list before the site script runs. The filter and a post's category link (`/insights?cat=...`) therefore work both before and after the rename. Max renamed the option the same day; staging shows "Press & Media" on the button, the row tags, the post tag and its link.

## Home hero on phones, from the mock-ups of 2 December (2 December 2026)

Max supplied three phone mock-ups (412 x 780), one per hero photo. Each was matched to its source photo by feature matching to read off the crop, and the headline boxes were measured from the pixels. Staging at 412 x 780 now sits within about one pixel of the mock-ups on all three photos.

| Photo | Crop anchor (`data-pos-m`) | Zoom (`data-zoom-m`) | Line centres, vw (`data-xm`) |
| --- | --- | --- | --- |
| Welder | 13% 50% (was 28%) | 1 (was 1.08) | 37.74, 35.07, 40.78, 55.95 |
| Buffalo | 68.1% 50% (was 73%) | 1.442, pinned to the bottom (was 1.4, pinned to the top) | 49.88, 26.03, 44.9, 64.44 |
| Ceramicist | 31.5% 50% (was 23%) | 1.101 (was 1.15) | 65.84, 62.38, 67.72, 56.67 |

- **Headline.** On phones it sits in the lower half: its middle is 71.8% of the way down the hero (it was centred), and it never comes closer than 20 px to the bottom on short screens. The size is 15.53vw, the 64 px of the mock-ups (it was 15vw). Third embed.
- **Lines.** Every line, the first included, now has its own position per photo. `data-xm` on each hero Image holds the centre of each of the four lines in vw from the left edge; the Home page's footer code reads it for the photo on show and sets each line's `left`, and the third embed centres every line on that point on phones. The desktop attributes (`data-x`, `data-x1`, `data-pos`) are untouched. The footer code now also re-applies itself when the window is resized, so turning a phone on its side swaps cleanly between the phone and desktop settings.
- **Not matched, on purpose.** The mock-ups' dark boxes hug the letters; the site's boxes keep their usual padding (0.14em each side), so each box is about 8 px wider on each side with the letters in the mock-ups' positions. The rows are 69.1 px tall against the mock-ups' 70 (the site's 1.08 line height), so lines sit within 2 px of the mock-ups vertically.
- **Other screen sizes.** The photo scales with the height of the screen and the headline with its width, so on a shorter phone the headline sits higher against the photo than in the mock-ups.

## Housekeeping before launch (2 December 2026)

Four items from section 8 of the launch checklist.

**Unused assets.** Every asset was checked against the published HTML of every page, the site stylesheet, every CMS item and all custom code. 34 photos were referenced nowhere and were deleted, leaving 74 assets: the old studio hero and the first People heroes (`wwa-hero-studio`, `people-hero`, `people-hero-v2`, `work-hero`, `contact-hero`, `wwd-hero-headphones`), the placeholder home photos and tiles (`hero-accountant`, `hero-sculptor`, `hero-welder.jpg`, `photo-tailor`, `photo-team`, `home-team`, `home-boardroom`, `people-core`, `people-fellows`, `people-advisors`, `people-headphones`, `people-potter`, `wwa-potter`, `wwd-train`, the three `approach-*`), superseded crops (`hero-welder-1474`, `hero-ceramicist-0839`, `hero-buffalo-0151`, four `question-*`) and unused frames from the Buffalo shoot (`hero-buffalo-1474`, `-1876`, `-2132`, `policy-shop-buffalo-1765`). Five of them had no copy in this folder and are saved in `assets/retired/`. The font files and favicons were left alone.

**The first person placeholder stays for now.** `person-placeholder.webp` is still the image Webflow publishes behind the three CMS-bound portraits on Our People (it is the `src` of a card whose person has no photo until the script swaps in `PERSON_FALLBACK`, the step placeholder). The connector cannot change the stand-in of a bound image: setting the image and binding it again leaves the published stand-in as it was. Deleting the file would leave those cards pointing at a missing image, so it was kept. To retire it: select each of the three card Images in the Designer, disconnect, pick `person-placeholder-step.webp`, reconnect to Photo, publish, then delete the old file. The pop-up's static image was moved to the step placeholder (`who-we-are.html` mirrors this).

**Unused classes.** 22 styles that sit on no published element were removed, leaving 261: `faq-note`, `jarr`, `jarrow`, `logo-shape`, `row-top`, `row-bot`, `start`, `start-title`, `srows`, `srow`, `srow-title`, `snum`, `sdesc`, `tline`, `trow` and the combos `.srow.soon`, `.srow-title.wipe`, `.start-title.sec-title`, `.start-title.sec-title.dark-title`, `.slot.slot-start`, `.slot.slot-start.right`, `.para.pgroup-intro`. Webflow classes carry no styling on this site (the CSS is in the embeds), so the only change to the published stylesheet is that these names left Webflow's one `outline-offset` rule. `Utility Page Wrap` and `Utility Page Content` are not on any page but belong to the password page, so they stay.

**Navigator.** No stray, empty or test blocks on any page. Hidden by decision: the FAQ sections on Our People and Join Us. Two things were fixed: the screen-reader heading on Our Insights read "Journal" (now "Our Insights"), and the Join Us email link was still `hello@breakwaterinitiative.com` (now `.org`, link and text). Noted and left: the job links on Join Us use Webflow's auto-named classes `Link` and `Link 2`; several links keep an old `href` custom attribute that Webflow ignores (the connector cannot remove it, `href` being a reserved name).

**Components.** Breakwater styles, Site header and Footer have one instance on each of the nine pages; Newsletter form lives only inside the Footer (its description said it was also on What we do; corrected); Wave CTA is on six pages (not Join Us, Privacy or Accessibility); Not found is on the 404 page. No page has a loose copy of `.nav`, `.foot`, `.wave` or `.news`.

**Site settings and custom code.** Time zone America/New_York, name "Breakwater Initiative website", language English, no custom domain yet, data collection off, no registered scripts. Head code: two font preloads (they match the stylesheet's font URLs), the `bw-js` class script, the newsletter form style, the view-transition style and the speculation rules. Footer code: the `#bw-foot` marker and the site script, identical to `breakwater.js` with the comments stripped. Page code: Home (hero gradient, phone hero script, JSON-LD), Join Us (hero gradient), Our People (square-card styles and script), the post template (Article JSON-LD) and noindex on the three empty templates. No test scripts, console output or placeholder text anywhere.

**Checked on staging after publishing.** All eleven URLs and the sitemap return 200; the class list of every page is identical to before; no page or stylesheet refers to a deleted file; every image loads.

## Launch essay: portrait strip at 2400 px (2 December 2026)

The draft post "Launch Essay" held a 1600 x 483 strip of five portraits. Post images fill the 54vw text column and Webflow serves body images at their upload size, so 1600 px was just enough on a 1440 px retina laptop and soft on anything larger. It is replaced by `launch-essay-portraits-2400.webp` (2400 x 725, 200 KB): the same layout at 1.5x, five panels with 8 px gutters in the post background (`#EEEDEC`), cut from photos 0793, 2100, 1969, 1474 and 0319 of the Buffalo shoot, left to right. `tools/essay-strip.py` makes it; each photo's crop (centre, top, height) is set at the top of the script. The file is in the site's assets and in the draft's body; the post is still a draft, with its placeholder text and excerpt. On phones the strip is about 106 px tall, which a larger file does not change.

## Mike Kubzansky: new portrait from a wider photo (2 December 2026)

Max supplied a full-resolution stage photo (`2024_Wired_TheBigInterview_MainStage_80353.webp`, 3668 x 5502), which replaces the tight 800 px crop and its drawn-on jacket. It went through `tools/portraits-nofill.py` with no tweaks, so it follows the same rule as the other fellows and advisors: 1080 x 1350, head 0.45 of the width, eye line 0.43 down, centred on the face, nothing added. The source is scaled down for once (0.67x), so it is sharp on retina screens; 137 KB. It is `assets/people/person-mike-kubzansky.webp` here and the site asset `person-mike-kubzansky-v3.webp`, set as his Photo in the People collection and published. Checked on staging: the card and the pop-up. The earlier site asset `person-mike-kubzansky-v2.webp` was deleted from the asset panel the same day, at Max's request, and `tools/portrait-mike-kubzansky.py` (the painted version of 27 November) is kept only as a record.

## Breakwater's edits of 7 December: six advisors, Kyla Scanlon, staff photos, "In the Media" (8 December 2026)

From "Final website feedback" (12/07/26 edits) and the folder "Dec 7 add - Fellows_Advisors_Staff".

**Six new advisors** in the People collection, each with the bio from the document and a photo: Anna Stansbury, Chris Hyams, David Autor, David Deming, Meghan Sullivan and Sayash Kapoor. The bios are the document's text, one `<p>` per paragraph (David Autor's has two), straight quotes made curly, and the links the document carried kept as links opening in a new tab (three in David Deming's, two in Meghan Sullivan's, seven in Sayash Kapoor's; `.modal-bio a` already underlines them). One correction: the document spells Sayash Kapoor's first name "Sayesh" once; it is "Sayash" on the site. David Autor's sentence "selected as one of two researchers across all scientific fields a NOMIS Distinguished Scientist" is as supplied.

**Advisor order** stays alphabetical by first name, so every advisor's Order number moved: Anna Stansbury 1, Chris Hyams 2, David Autor 3, David Deming 4, Don Gips 5, Elizabeth Wilkins 6, Ganesh Sitaraman 7, Meghan Sullivan 8, Michael Toscano 9, Mike Kubzansky 10, Oren Cass 11, Roy Bahat 12, Sam Hammond 13, Sayash Kapoor 14. Roy Bahat's entry was already a draft when these edits began (set in the CMS on the evening of 7 December), so thirteen advisors show; his card is still in `who-we-are.html`.

**Kyla Scanlon** (fellow) has her bio (the book title in italics) and photo. **Rachel Lipson** (senior fellow) has a photo too: it was in the folder though the document does not list it.

**Staff photos** for Eilis Klein, Becky Lee and Marie Revers.

**Portraits.** Fellows and advisors went through `tools/portraits-nofill.py` as usual (1080 wide, head 0.45 of the width, eye line 0.43, nothing added; the card shows the top square). Files shorter than 1350: David Autor 1080 x 1080, Meghan Sullivan 1080 x 1103, Kyla Scanlon 1080 x 1218. Enlargement from the supplied files: David Autor 3.8x (the source is 284 px wide, so he is soft, most of all in the pop-up), Sayash Kapoor 2.7x, Anna Stansbury 2.7x, David Deming 2.5x, Meghan Sullivan 1.8x, Rachel Lipson 1.3x, Kyla Scanlon 1.3x; Chris Hyams is scaled down. `DavidDeming.png` has one fully transparent column at its right edge, cropped off before cutting.

The three team portraits went through `tools/portraits.py 0.315` (1080 x 1350, the card shows the middle 1.78:1 band, the pop-up the middle 0.64-wide column at full height), which was extended for supplied headshots: a slug falls back to the file's base name; the source is read from `src/` in the work folder when it is there; `"side": 1` pads a small overrun at the side with the edge's colour; `"fill": "mirror"` builds the area above a photo from the backdrop alone when hair reaches the photo's top edge (the person is removed with the mask from `tools/person-matte.swift`, the gap filled from the backdrop either side, then mirrored upward and blurred). Tweaks used: `{"becky-lee":{"dy":-0.15,"dx":-0.01,"N":50},"eilis-klein":{"dy":-0.15,"side":1,"N":120},"marie-revers":{"dy":-0.185,"fill":"mirror"}}`. What is added, and seen only in the pop-up: plain backdrop above Becky Lee (top 25% of the file) and Eilis Klein (top 18%, plus 51 px of white at the left), soft foliage above Marie Revers (top 26%; her source is 468 x 393, enlarged 2.55x). On the cards nothing added shows; Marie Revers's hair touches the card's top edge.

The eleven files are `assets/people/person-<slug>.webp` (WebP, quality 82) and site assets of the same names; each is set as the person's Photo with the name as alt text.

**"Press & Media" becomes "In the Media"** ("to better reflect articles authored by the team and published in external outlets like NYT and CNN"). Three places changed:

1. The Insights filter button: text and `data-cat` are "In the Media".
2. The Our Work section label (`.press-label`).
3. The site script. Near the top, before anything reads a category, it retitles any `.jcat` or `.post-cat-text` whose text is "Press & Media" (any capitalisation) to "In the Media"; and the Our Work section now keeps posts whose category matches `/in the media|press/i`. So row tags, the filter, a post's tag and its link back to the filter, the Read more rows and the Our Work cards all say and follow "In the Media" already, and keep working once the CMS option itself is renamed.

**Left for Max:** rename the option in the CMS (Posts collection > settings > Category > "Press & Media" to "In the Media"); the connector can only change a field's name and help text, not its options. Until then the Editor's category list and the post page's structured data (read before the script runs) still say "Press & Media".

The footer code was replaced with the regenerated `tools/footer.min.js`, now written by `tools/minify-js.py` (block comments, indentation and blank lines stripped from `breakwater.js`; it reproduced the previous file byte for byte before the change). Staging's footer script was compared with the file after publishing: identical.

Checked on staging (8 December): Our People shows ten team, thirteen advisor and eleven fellow cards in order, every portrait loads, and the pop-ups for the eight new or changed people show the right photo, bio, links and italics; Insights filters to the three media posts from the button and from `/insights?cat=In%20the%20Media`; a media post's tag reads "In the Media" and links to that address; Our Work (`/work`) shows the label and the three cards.

Later on 8 December Max renamed the option in the CMS and published Roy Bahat's entry. Staging now shows fourteen advisors, and no page's source carries "Press & Media" any more (the script's retitling stays as a harmless fallback).

## Launch essay: final text in the draft; footnotes on every post (8 December 2026)

**The draft.** The Posts item that was called "Launch Essay" now holds the final essay: title, slug, excerpt (the Substack subtitle), author Molly Kinder, date 8 December 2026, category Ideas, Featured and pinned to Our Work as before, Image corners Square, no featured image. It is **still a draft**: the essay is under embargo until 6:00 a.m. Eastern on 8 December, the site publish does not publish a draft item, and its address returns 404 on staging. Publishing it is Max's call. For the same reason none of its text is in this repo, which is public: the working files sit in `assets/posts/` and are left out of git until the embargo has passed.

**Source.** Max sent a PDF (v4, dated 12.4) and a Substack preview. The Substack preview is the later text (25 notes against the PDF's 24, several spellings and titles corrected, a new closing quote card), so the body is built from it and checked against it word for word.

**`tools/substack-to-post.py`** turns a Substack post into the HTML the Body field takes: `python3 tools/substack-to-post.py <body.html> <out.html> [overrides.json]`, where `body.html` is the `body_html` value in the JSON inside the Substack page's `<script id="preloads-json">` (the page itself is rendered by script, so the article is not in its HTML). What it does:

| Substack | Body field |
| --- | --- |
| Paragraphs, bold, italics, lists, links | Kept; every other attribute dropped |
| `h2` section heads | `h2` |
| `h4` sub-heads | `h3` (the post template styles `h2` and `h3`) |
| Pull quotes and call-out boxes | `<blockquote>`, without the bold Substack sets them in (the template's quote is already larger, with the yellow rule) |
| Footnote markers | `<sup>n</sup>` |
| Footnotes | Closing paragraphs `<p><sup>n</sup> text</p>`, as in the other posts |
| Images | Whatever `overrides.json` gives for each, in order; a line of small print straight after an image becomes its `<figcaption>` |
| Subscribe box | Whatever `overrides.json` gives (nothing, here) |
| Google redirect links, `utm_` parameters | Unwrapped; dropped |
| Links holding only punctuation | Unlinked |

`overrides.json` also takes a `replace` list of exact old and new strings; each old string must occur exactly once, or the script stops.

**Choices made for this essay** (all in its overrides file):

- The portrait strip is the 2400 px figure already in the draft, centred, with Substack's caption as its `<figcaption>`. The same five people, in the same order, as Substack's strip.
- Substack's second image is a quote card (a picture of text). On the site it is the same quote as a `<blockquote>`, with the bold of its last sentence kept, so it is real text for search and screen readers. The card can go in as an image instead if Breakwater prefer.
- The subscribe box is dropped; the essay's closing "Subscribe here" links to the Substack's subscribe page.
- Links repaired: one to a non-existent `www.breakwater` address now goes to `/people`; the link to the site goes to `/`; an SSRN link that was a signed download URL, already expired, goes to the paper's abstract page; one Google redirect unwrapped.
- **One link removed and still needed:** an article title in the body linked to a placeholder address ending `tktk`. The title is left as plain text until Breakwater supply the address.
- Two typing slips mended: a straight-then-curly apostrophe after an italic title, and a full stop set in bold on its own.
- Left as the author has them: spaced hyphens used as dashes, an "a" where "an" is usual, footnote numbers placed before the punctuation, and links to two of Molly Kinder's own Substack posts that also exist as posts on this site.

**Footnotes, on every post.** Twenty-five notes after the closing line read as more of the essay, so the post template now treats notes as notes. This needs nothing from an author beyond the existing convention: a raised number in the text, and at the end of the post one paragraph per note that opens with the same raised number.

- The script (`breakwater.js`, the post section) finds the run of closing paragraphs that starts at the first one opening with a raised number, gives them `.fn` (the first also `.fn-first`) and the id `fn-N`, and turns each raised number in the text into a link to its note (`#fn-N`, labelled "Footnote N"; the first carries the id `fnref-N`) and the number at the start of each note into a link back (`#fnref-N`, labelled "Back to the text"). Raised text that is not a number, such as a thanks line set small at the top of a post, is left alone.
- The CSS (end of the "Later fixes" section, so in the third styles embed) sets the notes at 14px in a lighter grey under a hairline, and gives the notes and the numbers a `scroll-margin-top` (96px; 35vh for the way back) so a target lands clear of the fixed nav.
- **Webflow's own script hijacks same-page links**: it glides to the target and stops with it under the fixed nav, ignoring `scroll-margin`. So a click on a footnote link is caught on `window` in the capture phase and kept from Webflow (`stopPropagation`, no `preventDefault`), and the browser's own jump runs. The reference pages have no Webflow script, so this only showed on staging: test same-page links there.
- Images in a post load lazily and have no height until they arrive, so one that loaded above the target after a jump pushed it out of view. On a footnote click the post's unloaded images are switched to eager, and the jump is repeated as each one lands, for four seconds at most, and not at all once the reader scrolls or touches the page.

The third styles embed and the footer code were replaced (`tools/styles-c.min.css`, `tools/footer.min.js`) and the site published to staging. Checked there on "The Invisible Disruption", which has one note and six images: the live footer script is identical to the file; the note is marked and linked both ways and the unnumbered small print at its top is untouched; from a cold load, a click on the number lands the note 96px from the top and it stays there while five images load above it; the way back lands the number 35vh down; the browser's Back button returns to the note. The essay itself was checked in a local copy of the post template: 25 notes, 25 numbers, 25 links back.

## Our Insights: a category with no posts has no filter button (8 December 2026)

The filter row on Our Insights is four static links (All, News, In the Media, Ideas). News has no posts, so its button led to an empty list. The rule is now general: **a category button shows only if at least one published post has that category.**

- The site script (`breakwater.js`, the Journal section) counts once, on load, over every post in the list, the featured one included, comparing names without regard to capitals. A button whose category has none is set to `display: none` and takes no part in the filter. "All" always stays.
- It is not recounted afterwards, so a search that leaves a category with nothing to show does not remove its button; the "no posts" message appears as before.
- A link to a category with no button (`/insights?cat=News` while News is empty) opens on "All" with every post listed. Before, such a link, or one to a name that matches no button, left no button highlighted.
- Nothing to do when a category fills up or empties: publish or unpublish the post and the button follows on the next page load. A new category still needs its own link added to the filter row in the Designer (class `jcat-btn wipe`, attribute `data-cat` set to the option's name).

The footer code was replaced with the regenerated `tools/footer.min.js` and the site published to staging. Checked there (three Ideas posts, three In the Media, no News): the row reads All, In the Media, Ideas on desktop and phone; a search with no results leaves the three buttons in place and shows the message; `?cat=News` opens on All with six rows, `?cat=In%20the%20Media` opens on that button with three; the live script is identical to the file. On the reference page, with one post moved to News, the News button stays.

## Our People: advisors' and fellows' roles are their affiliations (8 December 2026)

Max sent Breakwater's "Founding Advisors and Fellows" sheet (13 advisors, 11 fellows, one affiliation line each) and asked for those lines in the **Role** field in place of "Advisor", "Senior Fellow" and "Fellow".

**CMS.** Role was rewritten on 23 People items (12 advisors, 11 fellows) and each was published. Meghan Sullivan's already carried the sheet's line. **David Autor is not on the sheet and still reads "Advisor".** The core team's roles are untouched. The text follows the sheet, with three house adjustments: curly apostrophes; hyphens the sheet's line breaks had split are restored ("early-stage", "Non-Resident"); book and paper titles are plain, because Role is a plain-text field and cannot carry italics. The words "Senior Fellow" and "Fellow" no longer appear on the fellows' cards; the group heading still says who is a fellow. The local reference page (`who-we-are.html`) carries the same 24 lines.

**Cards.** Role shows under the name on the card and in bold under the name in the pop-up. A one-word role became a line of up to 170 characters, so the cards needed three changes (the last section of `breakwater.css`, third styles embed):

- Every card fills the height of its row and the dark bar takes up the slack, so the bars in a row end level whatever the length of the text (all three groups, all widths).
- In the four-across groups (advisors, fellows) the role takes the bar's full width and "About" sits on its own line at the bottom right. It used to sit beside the role, which reserved 72 px of the column for it and left the text 65 px wide on a tablet. The core team's cards, three across with short roles, keep "About" beside the role.
- From 768 to 1023 px the four-across groups go three across (text column 188 to 264 px). At 1024 px and up they stay four across; on phones two across, as before, with "About" pinned to the bottom of the bar.

The pop-up needed nothing: the longest role runs to four bold lines above the bio.

The third styles embed was replaced (`tools/styles-c.min.css`) and the site published to staging. Checked there at 1440, 1024, 820 and 390 px: in every row of every group the bars are the same height; the role's text column is 271 px at 1440, 181 px at 1024, 204 px at 820 (three across) and 143 px on a phone; the core team's bars are unchanged at 100 px; the pop-up was opened on the two longest roles. The reference page gives the same measurements.

## Live on breakwaterinitiative.org (8 December 2026)

Max switched the site password off and published to the custom domain at 09:50 UTC on 8 December. Checked from outside a few minutes later:

- **Addresses.** `https://breakwaterinitiative.org` is the site. `www.breakwaterinitiative.org` and plain `http` answer with a permanent redirect to it. The certificate was issued on 7 December and runs to 7 March 2027.
- **Pages.** The sitemap lists thirteen addresses (seven pages, six posts), all on the live domain, and every one returns 200. A missing address, a person's item address and the draft essay's address return the 404 page. Every page carries the current footer script (identical to `tools/footer.min.js`) and the current third styles embed, so the footnotes, the Insights filter rule and the People cards' long-role layout are all live. No page mentions the staging address or loads anything over plain http.
- **Search engines.** The live robots.txt blocks nothing and names the sitemap. Staging's robots.txt disallows everything. At launch no page carried a canonical tag. Max set Site settings > SEO > Global canonical tag URL to `https://breakwaterinitiative.org` and published at 10:23 UTC; every page, on the live domain and on staging, now carries one canonical link to its own address on the live domain. The connector cannot read or set this field; it is changed in the dashboard only.
- **DNS.** Hosted at Cloudflare. A record to Webflow, `www` a CNAME to `cdn.webflow.com`, both at 60 seconds. Mail is untouched: Google MX, SPF, a Google DKIM key and DMARC (quarantine).
- **Staging is open too.** The password is one setting for every domain. Anything published to staging for review is readable by anyone who has the address.

**Publishing from now on.** A site publish from the connector, as used for every change in this sheet, goes to the webflow.io staging address only. The live domain keeps its last publish until the site is published to the custom domain (the Designer's Publish button with the custom domain ticked, or the connector when asked to). CMS items are different: publishing an item puts it on every domain at once.

**Home page title.** At launch it read "Tackling AIs Threat to Work". At Max's request the SEO title was corrected to "Breakwater Initiative - Tackling AI's Threat to Work" (the Open Graph and X titles copy it) and the site was published to both custom domains and staging at 10:09 UTC, the first live publish from the connector. No page had changed since Max's 09:50 publish, so nothing else went live with it. For two to three minutes after the publish some requests to the live domain timed out from the test machine; a full crawl at 10:13 returned 200 for all thirteen pages, and forty repeat requests to the pages that had timed out all answered.

Open items are in LAUNCH-CHECKLIST.md.

## llms.txt and robots.txt (8 December 2026)

`llms.txt` in this folder is a plain-text summary of the site for AI assistants, in the llmstxt.org layout: a title, a one-paragraph summary, the approach, the four big questions, the people, then link lists (Pages, Ideas, In the Media, Optional). Every sentence comes from the live site's copy and every link was checked. Max uploads it in Site settings > SEO and publishes; the connector cannot upload it. Nothing regenerates it: when a post is published, add a line under Ideas or In the Media, newest first (the launch essay was added before it was published, so upload the file once the essay is live), and edit the names when people change.

robots.txt was reviewed the same day and left alone: the live file names the sitemap and blocks nothing; staging's disallows everything.

## Launch essay live; llms.txt live (8 December 2026)

Max published the launch essay and uploaded `llms.txt` after the embargo lifted. Checked on the live site at 11:12 UTC:

- **Essay** (`/posts/its-time-to-build-the-breakwater`): returns 200 with its own title, excerpt as description and canonical tag. In a browser at 1440 and 390 px: Ideas tag, 8th December 2026, Molly Kinder; the portraits image loads (2400 px file); 25 notes, 25 numbers and 25 ways back, none broken; a click on the first number lands the note 96 px from the top; no sideways overflow.
- **Our Insights**: the essay is marked Featured, so it fills the Featured card above the filter; the six earlier posts follow; the filter reads All, In the Media, Ideas.
- **llms.txt**: served as plain text at `/llms.txt`, byte for byte the file in this folder.
- **Sitemap**: at 11:12 it still had the thirteen addresses from before the essay, because a CMS item publish does not rebuild it. At Max's request the site was published to both custom domains and staging at 11:35 UTC; the sitemap now lists fourteen addresses with the essay, all returning 200. Home, Our Work, Our People, Our Insights, Join Us and the essay were saved before the publish and compared after: no change. After publishing a post, publish the site too if the sitemap matters that day.

The essay's working files in `assets/posts/` are still not in the repo; Max edited the post in the CMS after they were made, so the CMS item is the essay's source, not those files.

## Our Insights: long row titles wrap (8 December 2026)

A News post added on launch day, "The Breakwater Initiative Launches to Lead a Bolder Policy Response to AI's Disruption of Work", has a title longer than its row. Row titles were held on one line (`.wipe` sets `white-space: nowrap` for the hover wipe) and the row's first grid column was `1fr`, which cannot shrink below its content, so the title pushed the date and author off the right edge. The page's content was 1497 px wide at 1440, and it overflowed at every width down to phones (850 px at 390). The body hides horizontal overflow, so visitors saw the row cut off, not a scrollbar.

**The fix** is three rules at the end of `breakwater.css`, so in the third styles embed:

- `a.jrow { grid-template-columns: minmax(0, 1fr) auto; }`, and `minmax(0, 1fr)` alone at 767 px and below (the phone layout is one column), so the title column can shrink.
- `.jrow .jrow-title { max-width: calc(100% - 1.5em); white-space: normal; }`: a row title wraps, and stops 1.5em short of the column so the hover arrow still sits beside its last line.

A wrapped title's hover wipe covers the whole title block in yellow, both lines as one rectangle. Short titles are unchanged. The same rows on a post's "Read more" list take the fix too.

**Checked** on staging and then on the live domain at 1440, 1280, 1024, 768 and 390 px: Insights, the launch essay, Home, Our People and Join Us are all exactly as wide as the screen; on Insights the meta's right edge sits on the gutter (1400 of 1440; 370 of 390). Our Work reports a wider scroll width on load only because its first photo starts off to the right before sliding in; nothing there is cut off and it was not touched.

Published to staging and to both live domains; the site publish also rebuilt the sitemap, which now lists the News post (15 addresses). `llms.txt` in this folder has a News section with the post; the uploaded copy needs replacing in Site settings > SEO.

## Where to change things later

Edit `breakwater.css` or `breakwater.js`, then re-create the snippets by pasting the file contents between the `<style>` or `<script>` tags.

| To change | Where |
| --- | --- |
| Colours, easing curves, text speed | The variables at the top of `breakwater.css` |
| Time between hero photos | `HERO_INTERVAL` at the top of `breakwater.js` |
| Hero captions, line positions, crop per photo | The custom attributes on each hero image |
| Which hero photo shows first | Order of the images inside `.hero-img` |
| Resting positions of the "Right now" lines | `.big .line:nth-child(n)` in the CSS |
| Resting positions of the wave words | `.wave-row:nth-child(n) .word` in the CSS |
| Section heights and element positions | Each section's block in the CSS. Values are in `vw`, where 1vw is 14.4px on the 1440px design |
| Where reveals trigger | The two `rootMargin` values in `start()` in the script |
| Phone layout | The `@media (max-width: 767px)` block. It matches Webflow's mobile landscape breakpoint |
| Footnote size, colour, rule and landing position | `.post-body p.fn`, `.fn-first` and `.post-body sup a` at the end of the CSS |
| A person's role (the line under the name) | The Role field on the People item. Any length; the card and the pop-up make room |
| Person cards: level bars, "About" position, three across on tablets | The `.pgrid` rules at the end of the CSS |

## Things to know

- **Changing a headline's wording** is safe if the number of lines stays the same. Adding or removing a line needs its `nth-child` offset adding or removing in the CSS.
- **Tablet.** Between 768px and 991px the desktop layout scales down in proportion. It has not had its own design pass.
- **Other pages.** The styles set the page background, font and link colours globally. Pages that don't use these sections will inherit those.
- **Debugging.** Add `?state=after` to the published URL to skip all motion and see the finished layout.
- **If something looks unstyled,** check the class name for typos first, then check that no style was added to that class in the Style panel.
