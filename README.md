# robofun-beginner-fall2026

Beyond Vibe Coding, beginner semester. Python for grades 5 to 8, Robofun Fall 2026,
110 West End Avenue. Two beginner sections, Monday and Friday, working through the
same fourteen required sessions. Session 6, the Mondrian, was added in October 2026,
and session 12, the coin grab, in November 2026. Monday has twelve dates and took
sessions 8 and 9 together on Nov 16; Friday has thirteen dates. So the last session,
the demo, has no date yet in either section, and the Friday bonus session is no longer scheduled; it stays on the site for
anyone who wants it. Session 9 has been tic tac toe since November 2026; the cipher
wheel, which had that date, is an extra page with no date.

Homepage: https://silvermanjonathan.github.io/robofun-beginner-fall2026/beginner_semester_hub.html
(`beginner_semester_hub.html` at the repo root; there is no `index.html`)

## Pages

| File | What it is |
|---|---|
| `beginner_semester_hub.html` | Course home. Session list, both calendars, how a session runs. |
| `beginner_constraints.html` | The published code constraint list, dated 2026-11-22. One frame loop, one exclusion list. |
| `standards_map.html` | Every standard code used, with its full statement and CASE identifier. |
| `semester_ledger_card.html` | The printable one-page card. Fourteen stamp boxes, a reference strip, an error-name table. |
| `session01_printing_names_input.html` | Printing, names, and input |
| `session01_extra_cards.html` | Session 1 extra cards: silly story, age calculator, bug hunt. For a student who finishes the build early. |
| `session01_extra_cards_key.html` | The session 1 extra cards' answer key. Linked from the session 1 teacher panel only. |
| `session02_comparisons_and_gates.html` | Comparisons and gates |
| `session02_worksheet.html` | Session 2 worksheet: and, or, and the stopping condition (chunks 4 to 6). Printed, and typed into on the projector. |
| `session02_worksheet.pdf` | The same worksheet as a PDF for printing: four pages, US letter, one part per page. |
| `session02_worksheet_key.html` | The session 2 worksheet's answer key. Linked from the session 2 teacher panel only. |
| `session02_extra_cards.html` | Session 2 extra cards: three-question quiz, guess my number, bug hunt. |
| `session02_extra_cards_key.html` | The session 2 extra cards' answer key. Linked from the session 2 teacher panel only. |
| `session03_loops_counters_lists.html` | Loops, counters, and lists |
| `session03_extra_cards.html` | Session 3 extra cards: times table, coin flips, bug hunt. |
| `session03_extra_cards_key.html` | The session 3 extra cards' answer key. Linked from the session 3 teacher panel only. |
| `session04_rock_paper_scissors.html` | Rock paper scissors. Ends with an extension: rock paper scissors lizard Spock. |
| `session05_functions_that_return.html` | Functions that return a value |
| `session05_extra_cards.html` | Session 5 extra cards: letter grades, dice game, bug hunt. |
| `session05_extra_cards_key.html` | The session 5 extra cards' answer key. Linked from the session 5 teacher panel only. |
| `session06_mondrian_rectangles.html` | A Mondrian made of rectangles. The first pygame window: one `tile` function, written line by line, called once per tile. |
| `session07_angles_and_shapes.html` | Angles and shapes on screen |
| `session08_strings_as_data.html` | Strings as data |
| `session08_worksheet.html` | Session 8 worksheet: trace hangman before you run it (the build, tools 1 and 2). Printed, and typed into on the projector. |
| `session08_worksheet.pdf` | The same worksheet as a PDF for printing: three pages, US letter. |
| `session08_worksheet_key.html` | The session 8 worksheet's answer key. Linked from the session 8 teacher panel only. |
| `session09_tic_tac_toe.html` | Tic tac toe. A two-player game in the terminal, written one line at a time, with an extension: play against the computer. |
| `session09_worksheet.html` | Session 9 worksheet: trace tic tac toe before you run it (chunks 5 and 9). Printed, and typed into on the projector. |
| `session09_worksheet.pdf` | The same worksheet as a PDF for printing: three pages, US letter. |
| `session09_worksheet_key.html` | The session 9 worksheet's answer key. Linked from the session 9 teacher panel only. |
| `session10_dictionaries.html` | Dictionaries |
| `session11_the_pygame_window.html` | The pygame window |
| `session12_coin_grab.html` | Coin grab. A stick figure you pick up with one click and put down with the next, a coin that jumps when touched, a score, and a time limit. Added November 2026. |
| `session13_grids_keys_game_state.html` | Grids, keys, and game state |
| `session14_commission_and_demo.html` | Commission and demo day |
| `friday_bonus_distance_and_bumpers.html` | Friday bonus: distance and bumpers |
| `extra_remainders_cipher_wheel.html` | Extra, no date: remainders and the cipher wheel. Session 9 until November 2026. |
| `showcase_every_project.html` | Showcase, no date yet: the finished program for every project from sessions 1 to 12, each with the places a student can change it and a prompt for Gemini. Added December 2026. |

## Environment

VS Code on the desktop, throughout. One graphics library, pygame, from session 6
onward: `pip install pygame`. There is no turtle in this course and no second
graphics library, because turtle does not run in our VS Code setup. Session 6 draws a
Mondrian out of rectangles and session 7 is a pygame drawing session carrying the
same angle arithmetic a turtle session would.

Students meet the frame loop twice, on purpose:

- **Sessions 6 and 7** hand it over as a working harness whose only job is to hold a
  finished drawing on screen. The drawing is done once onto a `pygame.Surface`
  above the loop, because the picture never changes.
- **Session 11** takes the same eight lines apart and moves the `fill` and the
  drawing inside the loop, because the picture now changes every frame. Its
  retrieval opener asks for those lines from memory.

Both placements are on the constraints page, in that order, so nobody has to guess
which one a given page uses.

If an earlier build was already uploaded, delete `session05_turtle_and_angles.html`,
`session04_functions_that_return.html`, `session04_extra_cards.html`,
`session04_extra_cards_key.html`, `session05_angles_and_shapes.html`,
`session06_strings_as_data.html`, `session07_debugging_clinic.html`,
`session06_angles_and_shapes.html`, `session07_strings_as_data.html`,
`session08_remainders_cipher_wheel.html`, `session09_dictionaries.html`,
`session10_the_pygame_window.html`, `session11_grids_keys_game_state.html`,
`session12_commission_and_demo.html`, `session09_remainders_cipher_wheel.html`,
`session12_grids_keys_game_state.html`, and `session13_commission_and_demo.html`
from the live repo. None of them exist here (seven were renumbered when the Mondrian
session was added, the cipher wheel page is now `extra_remainders_cipher_wheel.html`,
and the last two were renumbered when the coin grab session was added) and the hub
no longer links to them.

## Look and behaviour

**Palette: Lecture Light.** Built for a projector in a room with the lights on, which
is why it is a light theme. A projector adds light rather than removing it, so a dark
background becomes muddy grey on a wall under ambient light and low-contrast dark-on-dark
text disappears. Light ground, near-black text, three accents.

| Token | Hex | Used for |
|---|---|---|
| paper | `#F4F0E6` | page background, warm rather than glaring white |
| card | `#FFFDF7` | section panels |
| ink | `#17181B` | body text |
| ink-soft | `#4A4D53` | secondary text, kept dark enough to project |
| teal | `#0E4D52` | header band, headings, buttons, links |
| clay | `#9C2B22` | hinge question, teacher panel, stretch exit, warnings |
| ochre | `#8A5A00` / `#D99B12` | chunk labels, predict boxes, middle exit |
| green | `#1D5B39` | verified output boxes, opener, floor exit |

Every text and background pair clears WCAG AA for body text. The lowest ratio on any
page is 5.83 (ochre chunk labels on a card); most sit between 9 and 17. Base font is
18px with 15.5px code, sized to be read from the back of a room. No hairline borders:
rules are 2px and accent edges 6 to 8px, because 1px light-grey lines vanish when
projected. Nothing relies on colour alone; every coloured element also carries a text
label or a border-width cue.

**Code colors.** Every block of Python is colored the way VS Code's light theme colors
it, so the projected page and a student's editor look alike: control words purple
(`hk`), `def`, `True`, `and`, `or`, `in` and the `f` of an f-string blue (`hs`),
functions brown (`hf`), classes and modules teal (`hc`), variables navy (`hv`), CAPITAL
constants mid blue (`hn`), strings dark red (`hq`), escapes red (`he`), numbers dark
green (`hd`), comments green (`hm`); operators and brackets stay ink. The block is
`<pre class="py"><code>` on a white background with a visible border, and each color is
the VS Code hue darkened until it clears 7:1 contrast on white; `render.py` computes
the ratios and stops the build if one falls short. The same colors print. Color only,
never bold or italic, so every character keeps its width. Output boxes, the
expected/got sheets, and code inside a sentence stay plain. `build/hl.py` (copied from
the Advanced Python course, with its module list trimmed to pygame, random, math, and
time) adds the color when the page is built and asserts that stripping its spans gives
back the snippet exactly.

**Code size.** Code blocks and output boxes are 19px, a little over the 18px prose, so
they read from the back of the room. The page column is 1080px wide to fit them, and
paragraphs and list items are capped at 72ch so prose lines stay at reading length. On
a phone (760px and under) code is 15px and a wide table scrolls inside itself, so the
page never scrolls sideways. In print the code keeps its old 15.5px, so printed pages
and the PDFs do not reflow.

**Hints nest.** Every hint on the site opens one inside the next, the way the
Advanced course's ladders do: hint 2's button sits inside hint 1's box, and the
button that shows the answer, the line, or the real output sits inside the last
hint. So the hints come out in order and nothing can be opened out of turn. This
holds for the per-line "What goes next?" ladders, the hints on predict questions, and
the clues on the extra cards' bug hunts. `render.nest_hints` is the one function
that builds them. The session 5 build brief writes its three tools (`total_of`,
`tallest_of`, `average_of`) line by line this way, and session 6 writes `tile` the
same way.

**Indent guides.** Every code block shows the indent guides VS Code draws: a bar
down each four-space step of indentation, so even a single line shown on its own in a
hint shows how far in it goes. They are 6px wide in `#595959` (7:1 on white, checked
in `render.py` with the code colors), not VS Code's 1px light grey, because thin light
lines wash out on the projector. The bars run unbroken through blank lines inside a
block, as they do in VS Code. `render.indent_guides` puts each step's four spaces in a
`<span class="ig">`; each guide takes its height from the line it sits in, so it fits
the worksheet's tighter line spacing too, and its spaces never wrap. The spaces stay
spaces, so copied code keeps its indentation. The bars are borders, so they print.

**Reveals hide the real output.** Each chunk shows the code, then the prediction
question, then a button reading "Run it first, then check here". The button reveals
the verified terminal output *and* the explanation together. Nothing about what the
program prints is visible until the button is clicked, so a projected page cannot
give the answer away before students commit to a prediction. `validate.py` does not
check this; a separate check confirms no `<pre class="out">` block renders outside a
hidden `.ans` container.

## Repo conventions

- Flat repo. No subdirectories, no `index.html`. The hub is the homepage.
- All CSS and JavaScript inline in each file. Google Fonts is the only external
  dependency.
- No `localStorage`, no `sessionStorage`, no `indexedDB`. These pages are embedded
  in Google Sites by full-page URL and storage is blocked inside the iframe.
- Internal links carry a version pin: `?v=16`. Bump the pin on every page whose
  content changes, so the embed does not serve a cached copy.
- Re-upload the hub whenever a page is added, renamed, or removed, or the
  navigation will have gaps.
- Zero em-dash and en-dash characters anywhere in the prose. The validator fails
  the build if one appears.

## Standards

Every code on the site was resolved through the Learning Commons Knowledge Graph
connector on 2026-09-12 and printed with its CASE identifier so it can be checked.
Nothing was written from memory.

- New York Next Generation Mathematics: NY-4.MD.5, NY-4.OA.3, NY-5.OA.2, NY-5.OA.3,
  NY-5.G.1, NY-5.G.2, NY-6.EE.2, NY-6.EE.5, NY-6.EE.9, NY-6.NS.6, NY-6.NS.8,
  NY-6.SP.4, NY-8.F.1, NY-8.G.7
- Standards for Mathematical Practice, Multi-State: MP1, MP6, MP7, MP8
- New York Next Generation ELA: 5R3, 5W2, 5SL4

At most three per session, footered as "mapped to" rather than "aligned with".

No computer science standard appears anywhere on this site. The connector returned
nothing for the New York Computer Science and Digital Fluency codes or for CSTA
codes. When those codes are in hand, add at most three per session and keep the
"mapped to" wording.

## Build

The HTML is generated. Edit the content files, not the HTML.

```
build/standards.py     the resolved standards registry
build/sessions_a.py    sessions 1 to 4
build/session06.py     session 6, the Mondrian (added October 2026)
build/session09.py     session 9, tic tac toe (added November 2026), and its two figures
build/sessions_b.py    sessions 5, 7, and 8, and the cipher wheel extra page
build/session12.py     session 12, the coin grab (added November 2026): its programs, figures, build, and choices
build/sessions_c.py    sessions 10, 11, 13, and 14, and the Friday bonus
build/render.py        runs every snippet, then writes the site
build/validate.py      checks the written site
build/hl.py            colors Python code the way VS Code does; copied from the Advanced course
build/worksheet.py     the worksheet CSS, blocks, and projector typing script, shared by every sheet
build/ws02.py          the session 2 worksheet and its answer key
build/ws08.py          the session 8 worksheet (hangman trace tables) and its answer key
build/ws09.py          the session 9 worksheet (tic tac toe trace tables) and its answer key
build/picks.py         the three choices and the explanation for every What goes next? question
build/session13_build.py  session 13's build as four programs written one line at a time
build/builds.py        the other builds written one line at a time, with their questions and choices
build/extras.py        the extra cards and their answer keys, sessions 1 to 3 and 5
build/graphs.py        session 4's figures: the rules as arrows, and the tree of pairs
build/pdf.py           renders the worksheets to PDF
build/showcase.py      the showcase page: every project's finished program, its changes, and its Gemini prompt
```

```
pip install pygame --break-system-packages
python3 build/render.py
python3 build/pdf.py
python3 build/validate.py
```

`pdf.py` needs WeasyPrint (`brew install weasyprint` on a Mac). Run it after
`render.py` whenever a worksheet changes, then check the PDF's fonts are DM Sans,
JetBrains Mono, and Bricolage Grotesque; a machine that cannot reach Google Fonts and
does not have them installed falls back to its own fonts.

## Verification

`render.py` executes every code snippet and pastes the real captured output into
the page. No output box on this site was typed from expectation.

- Terminal snippets run under CPython 3.12, with real keystrokes piped in where the
  program calls `input`.
- pygame snippets run headless with `SDL_VIDEODRIVER=dummy` and
  `SDL_AUDIODRIVER=dummy`. `pygame.event.get` is patched to inject a QUIT event
  after a set number of frames, and `pygame.key.get_pressed` is patched to simulate
  held keys, so the printed probe lines on those pages are real. Since session 12,
  `pygame.mouse.get_pos` is patched too: a snippet's `inject` list can hold
  `[frame, "MOUSE", x, y]` items, and the mouse is at that position from that frame
  on. A headless snippet can carry a `seed`, as a terminal snippet can, and
  `"fast": True` swaps in a clock that does not wait, for a run of many frames
  (session 12's tool 3 runs 1811 frames to reach its 30 second time limit).
- Every snippet was executed. Nothing is syntax checked only. Where a chunk
  continues a program from an earlier chunk, the page says so on the page itself and
  the whole file was run together, with the earlier program supplied as a run prefix.
- Snippet files are named after their session, so tracebacks shown to students read
  `File "Jonathan_session02.py", line 3` rather than a temporary path. The house
  rule is that every student file starts with the student's first name, then an
  underscore, then the session; Jonathan stands in for the name on the pages.
- Output labels only claim a frame quota when the snippet actually contains a loop.
- A chunk or card with a `seed` runs with `random` seeded before the program starts,
  through the same `sitecustomize` hook, so a program that picks at random prints the
  same run every build and keeps its line numbers. The page labels that box "on one
  run" and the prose says the student's run will differ.

`validate.py` checks tag balance, reveal-button to answer-block parity, duplicate
reveal ids, `aria-controls` and `aria-expanded` on every reveal button, escaped angle
brackets inside `<pre>` blocks (with the color spans stripped first), that every
`<pre><code>` block carries the `py` class and only `hl.py`'s color classes and the
indent guide class, that every step of indentation in a code block sits in a guide
span, that no
output box carries color spans, absence of storage APIs, dash characters, banned
filler phrases (including any mention of a summer camp or another course), dead
internal links, the presence of a title and an h1 on every page, that every teacher
panel's timing rows sum to 90 minutes and include a ledger stamp row, and that no
captured `input()` prompt appears without the typed answer after it.

Terminal snippets that call `input()` run with a `sitecustomize` hook that echoes
the piped answer after the prompt, so the output box reads the way a student's
terminal does. The hook is installed on `builtins`, not prepended to the source, so
traceback line numbers are unchanged.

Chunks may carry a `hint` (a string or a list): each hint renders as its own
"Show a hint" button inside the predict box, above the run-it-first button, and
counts toward reveal parity.

A session with a `worksheet` entry gets a toolbar under its masthead (open the
worksheet, download the PDF) and a Files note in its teacher panel with the key.
`render.py` writes the sheet and key from `build/wsNN.py`. The sheet's programs are
read from the session's own chunks, so they cannot differ from the page. Every True or
False on the sheet and key is Python's own comparison, and every printed line in the
key comes from running the program at build time; the build stops if a run disagrees
with a row or with a number in a sentence.

Build briefs may carry `cards`: verified code blocks inside the brief (session 14's
engine). They run through the same harness as chunks and their output sits behind
the same reveal.

A session with an `extension` entry gets a section after "Where you can stop" for a
student who is past the stretch exit: an intro, verified `cards` with the same
reveal, numbered steps, and an expected and got table. Session 4 uses it for rock
paper scissors lizard Spock.

A chunk with a `steps` entry is taught one line at a time. The program so far (the
previous chunk's code, or the chunk's own `start`) sits behind a button; then each
step is a question for the room, "Line 9. What goes next?", with hints that open one
inside the next (hint 2's button is inside hint 1's box), the last hint being the line
with one blank written as `____`, and a final button that shows the line; then the
whole program sits behind a button. Each step's `label` names its line number, and
`render.py` checks the label and the line against the chunk's program, so a number
cannot drift from the code. A chunk or extension card with a `next` entry instead asks
one question for the whole block. Session 4 uses `steps` on chunks 2 to 8 and `next`
on the extension.

A session with an `extras` entry gets a section under "Where you can stop" that links
to its extra cards, and a Files note in its teacher panel with the answer key.
`render.py` writes both pages from `build/extras.py`. The cards are for a student who
finishes the build while the teacher is working with someone else: three programs per
session, two to write or finish and one short broken program to fix. A card uses only
what the course has taught by the end of its session. Every program on a card, every
stage of every bug hunt, and each Go further version is run at build time; the
finished runs, the error messages in the key, and the numbers the sentences quote come
from those runs, and the build stops if a run disagrees with a sentence, a clue, or a
table. A finished run on a card is shown openly, because it is the thing to aim for;
it uses the class `want`, not `out`, so the rule that no `out` block shows outside a
reveal still holds. Clues sit behind one button each. The card pages print from the
browser, one card to a sheet, with the clues printed and the answers left off.

## Known gaps

- Float topics are listed on the hub but not built: file input and output for a high
  score that survives a restart, sine waves and circular motion, coaster energy
  stages. A GUI float was removed: tkinter is not available, and a pygame version
  would need on-screen labels, which `pygame.font` is excluded from providing.
- The calendar assumes closures on Mon Sep 21, Mon Oct 12, and Fri Nov 27. Fri Oct 2
  falls in the intermediate days of Sukkot. Check the published Robofun closure list
  before committing a syllabus to families.
- Session 13 is the fullest session of the term and will not finish in 90 minutes.
  Nothing carries over between sessions; session 14 hands out a finished version
  of the session 13 room as its engine, printed on the page and verified at build
  time. The teacher copies it onto every machine, named in the house style
  (`Ada_session14.py`), before class.

## Printing history

- **2026-09-12, v5.** First build.
- **2026-09-13, v6.** Review round. Faults found and fixed, all of the kind neither
  guard could see: session 12 described an engine that existed nowhere; session 7's
  build referred to five broken cards that were not on the page; session 4 presented
  `def` as revision from a summer camp these students did not attend, and eleven
  passages across six pages referred to that camp; session 2's hinge described a text
  comparison that Python 3 does not perform (it raises TypeError); four pages said
  `python -c "import pygame"` prints nothing (pygame 2 prints a two-line greeting);
  sessions 6, 9, 11 and 12 planned for build work to carry over across a cold start;
  ten teacher panels gave the ledger stamp no time; session 3 miscounted how often
  `tallest` changes; `input()` output boxes showed prompts with no typed answer.
  Open decisions resolved: the tkinter float is dropped (no labels without
  `pygame.font`); if Fri Oct 2 is lost, the bonus date absorbs it. New checks added
  to `validate.py` for the classes of fault that could be mechanised.
- **2026-09-29, v7.** Session 2 worksheet added: and, or, and the while loop's stopping
  condition (chunks 4 to 6). Sheet, answer key, and a four-page PDF with one part per page, each program on
  the same page as its table. The worksheet helpers from the Advanced course
  now live in `build/worksheet.py` for every beginner sheet. The session 2 page gets a
  worksheet toolbar and a Files note in its teacher panel. `validate.py` accepts links
  to any file in the site (the PDF). Code blocks on every page are now coloured by
  role, VS Code Light+ style (`build/highlight.py`). Version pin bumped to `?v=7` on
  every page. `build/standards.py` added: the original was never committed, so it was
  rebuilt from the published standards map and session pages; the build reproduces
  every page byte for byte from it.
- **2026-10-05, v8.** Extra cards added for sessions 1 to 4 (`build/extras.py`): a card
  page and an answer key per session, twelve cards in all. Each session page links its
  cards under "Where you can stop", and each teacher panel links the key. Sessions 5
  onward have none yet. Version pin bumped to `?v=8` on every page. Built with Python
  3.11, which reproduces the v7 pages byte for byte; under 3.12 and 3.13 the same
  sources give the same colours but split f-string quote marks into their own spans,
  and one traceback on the session 7 page draws its caret line differently.
- **2026-10-18, v9.** A new session 4, rock paper scissors, inserted after session 3:
  eight chunks that build the game from the move list, a five-way gate, rounds,
  counters, the verdict, and the asking loop, with a first-to-three build and an
  extension for rock paper scissors lizard Spock. The debugging clinic is dropped.
  Functions that return becomes session 5, angles and shapes session 6, strings as
  data session 7, each on the next date; sessions 8 to 12 and the bonus keep their
  dates. Every cross-reference, stamp number, and the constraints page's "first
  taught" column renumbered. Session 8's opener retrieves the remainder from session
  6 in place of the clinic's bug types; session 12's card questions point at the
  reference strip's one-change-per-run line. Session 3's rock paper scissors extra
  card is replaced by coin flips, so the card does not give session 4 away, and the
  functions cards move to session 5 with `session05_` file names. `render.py` gains
  `seed` on chunks and cards, an `extension` section, and a fix for the hook's
  bytecode cache, which could hand one seeded run the previous run's seed. Version
  pin bumped to `?v=9` on every page.
- **2026-10-18, v10.** Session 4 reworked for the room. Chunks 2 to 8 and the
  extension card now open with a "What goes next?" question whose hints open one
  inside the next, the third being the code with one blank, and whose last button is
  the only place the chunk's code appears (`next` on a chunk, `ladder` in
  `render.py`). Three figures from `build/graphs.py`: the rules as arrows for three
  moves (chunk 4) and for five (the extension), and the tree of the six pairs that
  are not ties (chunk 3). A scoreboard line prints after every round from chunk 6
  on, and the build puts the ties counter on it. Version pin bumped to `?v=10`.
- **2026-10-18, v11.** Two style changes, no content changes. Python code is colored
  at build time the way VS Code does, by `build/hl.py` from the Advanced course (ten
  token classes, each color darkened to at least 7:1 on a white code background,
  checked in `render.py`); every code block is now `<pre class="py"><code>`, output
  and sheets stay plain, and the ledger card's reference strip colors only its code
  column. Code and output go from 15.5px to 19px, the column from 900px to 1080px
  with prose capped at 72ch, 15px code on phones with tables that scroll inside
  themselves, and the old 15.5px kept in print. Checked in Chromium at 1280px with
  every reveal open: the same 4 of 264 code blocks scroll sideways before and after
  (the longest `while` line in sessions 4, 5's key, 6, and 12), none new; at 390px no
  page scrolls sideways. Every page's prose and every block's plain text are byte for
  byte what they were. `session02_worksheet.pdf` re-rendered: same four pages, same
  five embedded fonts, white code boxes with the new colors. Version pin `?v=11`.
- **2026-10-18, v12.** Session 4 taught one line at a time: chunks 2 to 8 each open
  with the program so far behind a button, then one "What goes next?" question per
  new line, with hints that open one inside the next and the line behind the last
  button (`steps` on a chunk; the labels are checked against the code at build time).
  The game is finished at chunk 6; keeping score and the match verdict follow as two
  modifications to the working program, each line by line. The five-move figure's
  verbs now sit on their own arrows, in boxes the arrow passes through, placed by a
  clearance search so none lands on a crossing. Prose pass over the session for plain
  wording. Version pin `?v=12`.
- **2026-10-26, v14.** Indent guides in the hints, the way VS Code shows them but
  6px wide and dark grey so they survive the projector (see "Indent guides" above).
  No content changes: with the guide spans removed, every page is
  byte for byte what it was apart from the CSS and the pin. Checked in Chromium at
  1280px and 390px with every reveal open: every page is the same height as before,
  and the same code blocks scroll sideways, none new. The worksheet has no hints, so
  `session02_worksheet.pdf` was not re-rendered. Version pin `?v=14`.
- **2026-10-26, v15.** Indent guides on every code block, not only in the hints. Each
  guide now takes its height from its line and never wraps, so the worksheet's tighter
  code lines keep their spacing. Checked in Chromium at 1280px and 390px with every
  reveal open: every page is the same height as at v14, and the same code blocks
  scroll sideways. `session02_worksheet.pdf` re-rendered with WeasyPrint and the same
  three fonts (Bricolage Grotesque as the variable font, so headings keep their
  optical size): the same four pages and six embedded fonts, and against a render of
  the old page it differs only in the guide strips. It also now says "Session 2 of
  13", which the old PDF had as 12. Version pin `?v=15`.
- **2026-11-10, v16.** A new session 9, tic tac toe, in the cipher wheel's date
  (`build/session09.py`). Nine chunks write a two-player terminal game one line at a
  time: the board as a list of nine strings, `show`, one move, `winner` with its
  eight-way gate and test boards, the turn loop with `marks[turns % 2]`, the verdict,
  and a gate that refuses a taken square and a typed mark (chunk 8's output box is the
  real ValueError the first version of that gate gives). The build is a test sheet
  and the players' names; the extension is a computer opponent that picks at random.
  Two figures: the squares with their slot numbers, and the eight ways to win.
  `board[4] = "X"` is new syntax, added to the constraints page and, in place of
  `rack.find`, to the ledger card's reference strip. The cipher wheel becomes
  `extra_remainders_cipher_wheel.html`, an extra page with no date (`bonus` with a
  `tag` of Extra; `render.short` names such pages in lists); its line about the pair
  swap, which session 8 no longer has, is gone. Session 7's remainder chunk points at
  the new session 9, session 10's opener asks about a list slot instead of `find`,
  its codebook chunk no longer leans on the cipher, and session 12's timer chunk
  credits the remainder to sessions 7 and 9. Not done: the ledger card has no box for
  the extra page, and no extra cards exist for session 9. Version pin `?v=16`.
- **2026-11-18, v17.** A trial on session 8 only, of two study methods: saying a
  program's parts out loud, and tracing by hand. Tools 1 and 2 of the hangman build
  each get a plan, five named parts with one sentence each, shown above the line
  questions; each question is labelled with its part ("Part 3 of 5 · Gate"), and a
  "Say it back" box after the run asks the room to say the parts in order with the
  plan off the screen. `render.py` checks that every step names a part, that the
  parts come in order, and that no part is without a step. Tool 3, the picture, has
  no plan. New worksheet (`build/ws08.py`): one trace table for each tool, a row for
  each pass of `show`'s `for` loop on the page's own test call, and a row for each
  turn of the game on the page's own typed letters, with three worked rows each and
  three written questions. Every row is worked out with the page's own `show`
  function and checked against a real run of the page's program. Sheet, answer key,
  and a three-page PDF: tool 1 on page 1 beside its program, tool 2's program on
  page 2 facing its table on page 3. The session 8 page gets the worksheet toolbar, a
  line under each tool pointing at its table, and a Files note in its teacher panel.
  The teacher panel's minutes are unchanged; its If time runs out note says the
  tool 2 table can be done from the front. Checked in Chrome at 1280px and 390px
  with every reveal open: no sideways scroll on the session 8 page, the sheet, or the
  key. The PDF was rendered with WeasyPrint with Bricolage Grotesque, DM Sans, and
  JetBrains Mono embedded. `session02_worksheet.pdf` was not re-rendered. Version
  pin `?v=17`.
- **2026-11-18, v18.** A trace worksheet for session 9, tic tac toe (`build/ws09.py`),
  built the way session 8's was. Chunk 5: the eight tests of the gate in `winner`, one
  row for each, on the chunk's own test board after its typed 9. Each row carries its
  own line of the gate, so the function is not printed a second time; the lines are
  read out of `session09.py`. Students write the three strings each test compares and
  True or False, and "not made" for the test Python never reaches. Chunk 9: one row
  for each pass of the finished game's loop on the chunk's own typed moves, with the
  player, the branch that runs, `turns`, and what `winner(board)` returns. Three
  worked rows in each table and four written questions. Every row is worked out with
  the page's own `winner` function and checked against a real run of the page's
  program. Sheet, answer key, and a three-page PDF: chunk 5 on page 1, chunk 9's
  program on page 2 facing its table on page 3. The session 9 page gets the worksheet
  toolbar and a Files note in its teacher panel; its minutes are unchanged, and its
  If time runs out note says when each table is used. The session 9 page has no plan
  or part labels. Checked in Chrome at 1280px and 390px with every reveal open: no
  sideways scroll on the session 9 page, the sheet, or the key. The PDF was rendered
  with WeasyPrint with Bricolage Grotesque, DM Sans, and JetBrains Mono embedded.
  The session 2 and session 8 PDFs were not re-rendered. Version pin `?v=18`.
- **2026-11-18, v19.** Every What goes next? question is now a line with a blank and
  three choices, in place of the hint ladder. There are 110: the 107 line questions
  in sessions 4, 5, 6, 8, and 9, and the three single questions in session 4's
  extension, session 6's chunk 5, and session 9's extension. The line is on screen
  with one or two blanks from the start. A wrong choice opens one sentence that says
  why it does not fit. The right choice opens the finished line, a short explanation
  of why that code is right for this program, and the step's note. Opening one
  choice closes the others. The choices and explanations are in `build/picks.py`,
  one entry for each step; `render.py` fills the blank with each choice and stops
  the build unless the right one gives exactly the step's line and each wrong one
  gives something else, and unless every step has an entry. Lines that had three or
  more blanks now have two. The two "move these lines" questions (session 4 chunk 5,
  session 9 chunk 8) have sentences as choices and no blank. The right choice is
  not always in the same place: its position is worked out from the question's id.
  The teacher text that said to open hints in order now says to ask the room to
  pick before clicking. The hint text is still in the generators' `hints` entries
  and is not shown; hints on prediction questions and on the extra cards are
  unchanged. Checked in Chrome at 1280px and 390px with every answer open: no
  sideways scroll on the five session pages. The worksheets and their PDFs are
  unchanged. Version pin `?v=19`.
- **2026-11-18, v20.** Session 12's build is now written out one line at a time, the
  way sessions 8 and 9 are (`build/session12_build.py`). Four tools, each a whole
  program that starts from the one before: the level printed in the terminal (the
  floor exit); the room in a window with a player that moves one tile for each press
  and is stopped by walls; coins and a score (with tool 2, the middle exit); and a
  trap tile, three lives, game over, and restart. 33 What goes next? questions, each
  a line with a blank and three choices in `build/picks.py`. Line labels are worked
  out from the programs. Each program is run at build time, tools 2 to 4 headless
  with key presses fed in, and each tool's prediction is answered from that run.
  Choices made to fit the course's rules: the level is 5 rows by 7 columns; coins
  are tile value 2 and the trap is tile value 3; movement works out `next_row` and
  `next_col` first, so every gate is flat; restart reads the R key with
  `get_pressed`, which keeps every line under 73 characters. The brief keeps its
  five steps, its expected and got sheet, and its exits, and gains an intro that
  sets the scene. The teacher panel's minutes are unchanged; its If time runs out
  note says which tool is which exit. Session 13's engine is unchanged, and it
  differs from this program (a larger level, a patrolling enemy, a spawn timer).
  Checked in Chrome at 1280px and 390px with every answer open: no sideways scroll
  on the session 12 page. Version pin `?v=20`.
- **2026-11-18, v21.** Every build that is a program is now written out one line at
  a time, the way sessions 5, 8, and 12 are. New in `build/builds.py`: sessions 1,
  2, 3, 4, 6, 7, 9, 10, and 11, the Friday bonus, and the cipher wheel extra page.
  97 more What goes next? questions, each a line with a blank and three choices,
  kept beside its step. Each build has a finished program (two for session 10),
  written here to fit its brief, its exits, and the course's rules, and run when
  the site is built. Line labels are worked out from the program, and each tool's
  prediction is answered from the real run. Where a build starts from an earlier
  program (session 4's chunk 8, session 9's chunk 9, the window files of sessions
  6, 7, and 11, the bonus page's bouncing ball), that program is behind a Show
  the program so far button. Session 6's build is a student's own picture, so its
  tool works through one example plan. Session 9's tool covers the names; the
  test sheet is unchanged. Session 13 has no tool, because it is a commission on
  a finished program. The briefs keep their steps, sheets, and exits, and the
  teacher panels' minutes are unchanged. Checked in Chrome at 1280px and 390px
  with every answer open: no sideways scroll on the 14 pages that have questions,
  and no question's code is wider than its box. Version pin `?v=21`.
- **2026-11-22, v22.** New session 12, Coin grab (`build/session12.py`), between the
  pygame window and the room of tiles. A stick figure follows the mouse, a coin jumps to a
  random spot when the figure touches it, and the terminal keeps the score. Five
  chunks: a Rect and its edges, the overlap test written by hand, `colliderect` as
  the reveal after it, a square that follows the mouse, and `draw_player`, a
  function that draws a stick figure inside the player's Rect in place of the
  square (its arms are a thin rectangle so every line fits the code box). The build is one
  program in three tools, 20 What goes next? questions, each a line with a blank and
  three choices kept beside its step: the coin jumps (the floor exit, 39 lines of
  code), a score and a win at ten coins (the middle exit), and three coins in a list
  with a 30 second time limit (the stretch exit). An extension gives the two
  `randint` lines a name, `move_coin`. Choices made to fit the course's rules: the
  mouse moves the player, so no key handling is needed before session 13;
  `playing` is 1 or 0, like `running`, and every gate is flat, joined with `and`;
  the time limit counts frames and compares with `SECONDS * FPS`, so there is no
  `//` and no `%` timer ahead of session 13; the score is printed in the terminal
  and the window shows a win or a loss by its colour, so there is no `pygame.font`;
  the three coins are a list written out in full, because `append` is not taught.
  New on the constraints page: `pygame.Rect`, `colliderect`, and the mouse
  position, first taught in session 12; KEYDOWN and frame timers are now session
  13. The constraints page is republished with the date 2026-11-22. Three lines
  are added to the ledger card's reference strip, and the card has fourteen stamp
  boxes. The standards are three codes already in the registry (NY-5.G.1,
  NY-6.NS.8, NY-6.EE.5); nothing new was resolved.
  Renumbering: Grids, keys, and game state is session 13
  (`session13_grids_keys_game_state.html`, `build/session13_build.py`) and
  Commission and demo day is session 14 (`session14_commission_and_demo.html`,
  engine file `Jonathan_session14.py`). Every cross-reference, stamp number, and
  first-taught entry follows. Session 13's opener now retrieves from the coin grab
  in place of the dictionary question. The
  Friday bonus and the cipher wheel are numbers 15 and 16 inside the build. The
  course is fourteen sessions. Monday took sessions 8 and 9 together on
  Nov 16 and takes session 12 on Nov 23, before sessions 10 and 11 (Nov 30, Dec 7);
  session 13 is Mon Dec 14. Friday takes session 12 on Dec 11, in number order. So the page is written to need only sessions 1 to 8:
  its opener retrieves session 6's four numbers and session 3's counter, and chunk 4
  says what the loop does on every frame and what the knob block is, without leaning
  on session 11. The hub's Monday calendar is in date order. Session 13 has Mon
  Dec 14 and Fri Dec 18, and session 14 has no date in either section; those two
  dates are still to be decided.
  Harness: `pygame.mouse.get_pos` is patched so a run can be given mouse positions,
  a headless run can be seeded, and a run of many frames can use a clock that does
  not wait. The mouse positions for the three tools are worked out by
  `session12.chase`, which plays the game's rule with the same seed and stops the
  build if a visit to a coin is not exactly one grab. A seeded tool's output box is
  now labelled "on one run", which also changes that label on session 4's build.
  Checked in Chrome at 1280px and 390px with every answer open: no sideways scroll
  on the session 12, 13, and 14 pages, the hub, the constraints page, the ledger
  card, or the standards map, and no code on the session 12 page is wider than its
  box at 1280px. The checking machine could not reach Google Fonts, so the three
  fonts were installed on it first. The three worksheet PDFs
  were rendered again with WeasyPrint, because each sheet's header now says "of
  14" and session 9's sheet has a new Monday date; the page counts are unchanged (4, 3, 3) and Bricolage Grotesque, DM Sans,
  and JetBrains Mono are embedded. Version pin `?v=22`.
- **2026-11-23, v23.** Session 12's opener is now a review of where things are in a
  pygame window, in place of the retrieval questions on session 6's four numbers and
  session 3's counter. Four short parts, each with a picture of the 600 by 400
  window drawn on a grid (two numbers for every spot, y goes down, finding a spot,
  a rectangle starts at its top left corner), and nine multiple-choice checks in the
  same style as the What goes next? questions: every wrong choice says why, and the
  right choice explains, with a picture on four of them. The pictures are drawn by
  `window_figure` and its helpers in `build/session12.py`. `render.py` renders an
  opener's `flow` list (teach parts and checks) before any `questions`, and
  `pick_block` now skips the code line when a choice has none and can show a
  picture after the explanation; no other page changes. The opener is 15 minutes,
  so chunk 1 is 6 minutes, the hinge 3, and the build 25; the timing still sums to
  90. Checked in Chrome at 1280px and 390px with every answer open: no sideways
  scroll. Version pin `?v=23`.
- **2026-11-23, v24.** "Knob block" is gone from the course: the capital names at
  the top of a game file are now called the main variables, in the code comments
  (`# ---- main variables: every number the game depends on ----`), in the prose and
  choices of sessions 11 to 14 and the Friday bonus, and on the constraints page.
  Session 11's chunk 6 is now "Main variables at the top". No program changed except
  that comment line. Version pin `?v=24`.
- **2026-11-23, v25.** Session 12 has a new chunk 6, "Click to pick it up, click to
  put it down". The player starts at (100, 200) and follows the mouse only while it
  is held: a click on the figure (`MOUSEBUTTONDOWN`, then `player.collidepoint(mouse)`)
  picks it up, and the next click anywhere puts it down, so a click is free for
  something else while the figure is down. The click is noted in the event loop as
  `click = 1` and handled by two flat gates joined with `elif`; the wrong choice
  `if` explains why the figure could then never be put down. Five What goes next?
  questions. Tools 1 to 3 start from chunk 6's file, so the floor program is 51
  lines. The harness takes `[frame, "CLICK", x, y]`, which sends a
  MOUSEBUTTONDOWN and moves the mouse there; `session12.chase` clicks the figure on
  frame 1. Timing: chunks 1 and 3 are 5 minutes, chunk 6 is 7, the build is 20.
  `collidepoint` and the mouse click are on the constraints page and the reference
  strip. Version pin `?v=25`.
- **2026-11-23, v26.** Every Predict question on session 12, and its hinge question,
  is now multiple choice with three answers, in the style of the What goes next?
  questions: each wrong answer says why, and the right answer opens the explanation
  and then the real output. The questions are shorter. `reveal` in `render.py`
  takes a `pick` (right answer and two wrong ones, each with its reason) on a
  chunk, tool, card, or hinge; without one it is the old show-the-answer button, so
  no other page changes. Version pin `?v=26`.
- **2026-11-23, v27.** Session 12: every line that a part adds or changes now has a
  question of its own, and each part opens with "Where the new lines go", a list
  of the places it changes in the file, from the top down, in the order the
  questions take them. Chunk 6 gains four questions (the player's new starting
  spot, `click = 0`, `mouse = pygame.mouse.get_pos()`, the last print), which had
  been only in notes. Tool 3's frame counter is two questions, one for each line.
  Chunk 5 has a list and no questions. Tool 1's "program so far" button now shows
  chunk 6's file; it had shown chunk 5's. `render.py` stops the build if a part
  with a list has a new line with no question (`check_cover`). Version pin `?v=27`.
- **2026-11-23, v28.** Session 12 has no "What is new today" section, and no "New"
  count in its header; the page starts at the opener. The note on how the session
  is built (line counts, what it needs from earlier sessions) moved to the teacher
  panel as "About this session". Set by `"no_new_section": True` in
  `build/session12.py`; other sessions are unchanged. Version pin `?v=28`.
- **2026-11-23, v29.** Session 12's teacher panel holds only "Mapped to" and
  "Learning components behind those codes". The timing, the misconceptions table,
  "About this session", and "If time runs out" are no longer on the page; they stay
  in `build/session12.py` (`"teacher_standards_only": True` hides them). Other
  sessions are unchanged. Version pin `?v=29`.
- **2026-11-23, v30.** Session 12 starts with "Learning objectives": six things a
  student can do by the end of the session, from finding a spot by its (x, y) to a
  score that counts each coin once. Set by `"objectives"` in `build/session12.py`;
  `render.py` shows the list above the opener on any session that has one. Version
  pin `?v=30`.
- **2026-11-23, v31.** Session 12's learning objectives are set larger: 24px, against
  18px for the rest of the page. Version pin `?v=31`.
- **2026-11-23, v32.** In session 12's chunk 6 and three build tools, the lines that
  are already in the file now sit between the questions ("Lines 2 to 7, already in
  your file. Nothing to type here."), so the file reads from the top down as the
  questions go. `line_ladders` does this for any part with a `places` list. The
  three questions that asked for two names far apart (COIN_SIZE and COIN, GOAL and
  WIN, SECONDS and LOSE) are now two questions each, so no question skips over
  lines. Version pin `?v=32`.
- **2026-11-23, v33.** Session 12: no typing until the build, and then one program
  typed from line 1 to the last line in order. Chunks 1 to 6 are on the projector,
  with the room answering. The build is the game with a score and a win at ten
  coins (70 lines with blanks, 61 without), with 22 What goes next? questions, each
  placed right before the line it asks about; the lines between them say "type these
  lines as they are". The questions are chunk 6's and tools 1 and 2's, relabelled
  against the finished game (`GAME_STEPS` at the end of `build/session12.py`).
  Tool 1 and tool 2 are no longer separate parts; tool 3 stays as "If you finish
  early", which goes back into the file. Chunk 6 shows its code whole, with no
  questions. Timing (in the hidden teacher notes): typing starts at 0:45 and runs
  40 minutes. Version pin `?v=33`.
- **2026-11-23, v34.** Session 12 has two banners: "No typing. Just thinking." above
  the opener, and "Typing starts here." above the build. Set by `"banners": True`.
  Version pin `?v=34`.
- **2026-12-06, v35.** New page, `showcase_every_project.html` (`build/showcase.py`),
  for a session where each student takes one finished project, changes it, and shows
  it to their family. It is not one of the fourteen sessions and has no date yet; the
  hub lists it after the extra page, marked S. The page has thirteen projects: the
  build of each of sessions 1 to 12, with session 12 twice (the game, and the longer
  game with three coins and a time limit). Each project has three parts, each behind
  its own button. Part 1 is the whole program, with a Copy the program button and one
  real run behind a second button. Part 2 is where the program can be changed by
  hand: 44 changes in all, each one the line to find and the line to type, with a
  sentence on what changes. Part 3 is a prompt for Gemini with a blank for the
  change the student wants, a Copy the prompt button, and three ideas for the blank.
  The prompt asks for the whole program back, `# NEW` on every line added or changed,
  as few changed lines as possible, nothing from the course's exclusion list, and a
  one-sentence explanation of each new line; for a window program it also asks for
  the one frame loop and no `pygame.font`. A section near the top gives the steps for
  working with Gemini and two more prompts (explain a line again, fix an error). The
  page ends with run, point, tell. It has no opener, hinge, exits, or teacher panel.
  Nothing is typed twice: each program is read from its session's own build
  (`builds.py`, `sessions_b.py`, `session12.py`), and session 5's three tools are
  joined into one file with the functions at the top. Every program is run when the
  site is built, and so is every change: `showcase.py` makes the edit to the program
  and runs the result, with the same typed answers, seed, frames, and mouse as the
  session page unless the change gives its own. The build stops if a line to find is
  not in the program exactly once, if a changed program ends with an error, or if a
  run does not print what a sentence says it prints; three sentences have a second run
  of their own for this. Not machine-checked: the ideas for Gemini, and what a window
  looks like after a change (seven of the changed windows were saved as pictures and
  looked at by hand). The copy buttons use `navigator.clipboard` and fall back to
  `document.execCommand('copy')`, because the pages are shown inside another site's
  frame. Built with Python 3.13 and pygame 2.6.1, which give every other page byte
  for byte apart from the pin; the hub gains one list item. Checked in Chromium at
  1280px and 390px with every part open and the three fonts loaded: no sideways
  scroll, and at 1280px no code is wider than its box. Version pin `?v=35`.
