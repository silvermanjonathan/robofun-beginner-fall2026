"""The showcase page: the finished program for every project from sessions 1 to 12.

A student picks one project, gets it running, changes it, and shows it to their family.
Each project has three parts, each behind its own button:

  1. the whole program (the answer key), with a button that copies it;
  2. where the program can be changed by hand: the line to find and what to type;
  3. a prompt for Gemini, for a change that is too big to make by hand, and ideas for it.

Nothing on this page is typed a second time. Every program is read from the build it
belongs to (builds.py, sessions_b.py, session12.py), so it cannot differ from its session
page. Every program is run when the site is built. So is every change listed under it:
the generator makes the edit to the program and runs the result, and the build stops if
the line to find is not in the program exactly once, if the changed program ends with an
error, or if a run does not print what a sentence on the page says it prints.

render.py imports this module the way it imports extras.py, and writes one page:
showcase_every_project.html.
"""

import html

import render

# the hub links to this page, so its name, title and subtitle are kept in render.py
SLUG = render.SHOWCASE_SLUG
TITLE = render.SHOWCASE_TITLE
SUBTITLE = render.SHOWCASE_SUB
DATE = render.SHOWCASE_DATE

HEAD = """
<style>
.picks{display:grid; gap:10px; grid-template-columns:1fr; margin:0 0 6px}
@media(min-width:760px){.picks{grid-template-columns:1fr 1fr}}
.picks a{display:block; border:2px solid var(--rule); border-left:8px solid var(--teal);
  border-radius:5px; padding:10px 14px; background:#FFFDF7; text-decoration:none;
  font-weight:700; font-size:19px}
.picks a:hover{background:#EFE9DA}
.picks a span{display:block; font-family:'JetBrains Mono',monospace; font-size:13px;
  color:var(--ink-soft); font-weight:700; margin-top:2px}
section.project{border-left:8px solid var(--teal)}
.fold{margin:0 0 12px}
.fold > button.rev{display:block; width:100%; text-align:left; font-size:19px; padding:14px 18px}
.fold > .ans{border-top:0; padding-top:0; margin-top:14px}
.fold .inner{margin:0 0 16px}
.chg{border:2px solid var(--rule); border-left:6px solid var(--ochre-line); border-radius:5px;
  padding:16px 18px 4px; margin:0 0 16px; background:#FFFDF7}
.chg .lbl{font-family:'JetBrains Mono',monospace; font-size:13px; letter-spacing:.08em;
  text-transform:uppercase; color:var(--ochre); font-weight:700; margin:0 0 6px}
.chg pre{margin:0 0 12px}
pre.prompt{white-space:pre-wrap; overflow-wrap:anywhere; background:#FFFFFF; color:var(--ink);
  border-left:6px solid var(--teal); font-family:'DM Sans',system-ui,sans-serif;
  font-size:18px; line-height:1.55}
button.copy{font-family:'DM Sans',sans-serif; font-size:16px; font-weight:700;
  background:var(--card); color:var(--teal); border:2px solid var(--teal); border-radius:4px;
  padding:9px 16px; cursor:pointer; margin:0 0 14px}
button.copy:hover{background:#EFE9DA}
@media (max-width:760px){
  main{padding:22px 16px 8px} header.top{padding:24px 16px 20px} section{padding:18px 16px}
  pre.prompt{font-size:16px}
}
@media print{
  button.copy,button.rev{display:none} .ans{display:block}
}
</style>
<script>
/* Copy a program or a prompt. The page is shown inside another site's frame, where the
   newer clipboard call can be refused, so there is an older way to fall back on. */
document.addEventListener('click', function(e){
  var b = e.target.closest('button.copy');
  if(!b) return;
  var src = document.getElementById(b.getAttribute('data-copy'));
  if(!src) return;
  var text = src.textContent.replace(/\\s+$/, '') + '\\n';
  var label = b.getAttribute('data-label');
  function say(ok){
    b.textContent = ok ? 'Copied' : 'Could not copy. Select the text and copy it yourself.';
    setTimeout(function(){ b.textContent = label; }, 2500);
  }
  function oldWay(){
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.top = '0';
    ta.style.left = '-9999px';
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (err) { ok = false; }
    document.body.removeChild(ta);
    say(ok);
  }
  if(navigator.clipboard && navigator.clipboard.writeText){
    navigator.clipboard.writeText(text).then(function(){ say(true); }, oldWay);
  } else {
    oldWay();
  }
});
</script>
"""


# ------------------------------------------------------------------ the programs

SESS = {s["num"]: s for s in render.SESSIONS}


def tools(n):
    return SESS[n]["brief"]["tools"]


def session5_program():
    """Session 5's three tools as one file: the three functions, then the list and the prints."""
    t1, t2, t3 = tools(5)
    prefix = t3["prefix"]
    cut = prefix.index("heights = ")
    defs = prefix[:cut]                      # total_of and tallest_of, each followed by a blank line
    avg_def, print3 = t3["code"].split("\n\n")
    assert avg_def.startswith("def average_of(") and print3.startswith("print(")
    tail = t3["start"][t3["start"].index("heights = "):]   # the list and the first two prints
    program = defs + avg_def + "\n\n" + tail + "\n" + print3
    for part in (t1["code"].split("\n\n")[0], t2["code"].split("\n\n")[0], avg_def):
        assert part in program
    for t in (t1, t2, t3):
        assert t["code"].split("\n\n")[-1] in program
    return program


def run_of(tool, **over):
    """How a session page runs a tool: the same typed answers, seed, frames and mouse."""
    cfg = {k: tool[k] for k in ("run", "stdin", "seed", "frames", "inject", "fast") if k in tool}
    cfg.update(over)
    return cfg


# One entry for each project. "code" and "cfg" come from the session's own build.
# A change is a list of edits, each one of:
#   ("swap", old, new)    old is whole lines of the program, found exactly once
#   ("add", anchor, new)  new goes on the line under anchor
#   ("gap", anchor, new)  the same, with one empty line left between
#   ("end", new)          new goes at the end of the program
#   ("off", old)          a # goes in front of old, so Python skips it
# "stdin" types different answers for that change's run, "expect" lists text its output
# must hold, and "proofs" are extra runs that check a sentence in "say".
PROJECTS = [
    {
        "id": "p01", "num": 1, "kind": "terminal",
        "title": "The rider card",
        "what": "The program asks a rider three questions: a name, a height, and a number of "
                "tickets. Then it prints two sentences that use the answers.",
        "gem": "It asks a rider for a name, a height, and a number of tickets, and prints two "
               "sentences about the rider.",
        "code": lambda: tools(1)[0]["code"],
        "cfg": lambda: run_of(tools(1)[0]),
        "changes": [
            {"title": "Ask a question in your own words",
             "edits": [("swap", 'name = input("Rider name: ")', 'name = input("What is your name? ")')],
             "say": "The first question now reads <code>What is your name?</code> The answer still "
                    "goes into the variable <code>name</code>, so the other lines work as before. "
                    "Keep the space before the closing quote mark. Without it, the typed answer "
                    "touches the question.",
             "expect": ["What is your name? Ada"]},
            {"title": "Give five more tickets",
             "edits": [("swap", "tickets = tickets + 1", "tickets = tickets + 5"),
                       ("swap", 'print(f"With one more, {name} has {tickets} tickets.")',
                        'print(f"With five more, {name} has {tickets} tickets.")')],
             "say": "Two lines change, because the number 1 is in the arithmetic and the word "
                    "<code>one</code> is in the sentence. If the rider types 3 tickets, the last "
                    "line says the rider has 8.",
             "expect": ["With five more, Ada has 8 tickets."]},
            {"title": "Ask a fourth question",
             "edits": [("add", "tickets = int(tickets)", 'ride = input("Which ride do you want? ")'),
                       ("end", 'print(f"{name} wants to go on {ride}.")')],
             "say": "The new variable <code>ride</code> holds the answer to the fourth question. "
                    "The new last line prints it in a sentence.",
             "stdin": "Ada\n52\n3\nthe coaster\n",
             "expect": ["Ada wants to go on the coaster."]},
        ],
        "ideas": ["ask for the rider's age too, and print how old the rider will be in 10 years",
                  "print the rider's answers as a card, with a line of stars above it and below it",
                  "ask how many friends are coming, and print how many tickets the group needs"],
    },
    {
        "id": "p02", "num": 2, "kind": "terminal",
        "title": "The ride operator",
        "what": "The program asks for a rider's height, then asks if the rider has a ticket. It "
                "keeps asking about the ticket until the answer is yes or no. Then a gate, the "
                "<code>if</code>, <code>elif</code>, and <code>else</code> lines, prints one of "
                "three messages.",
        "gem": "It asks for a rider's height and whether the rider has a ticket, and prints "
               "whether the rider is cleared to ride.",
        "code": lambda: tools(2)[0]["code"],
        "cfg": lambda: run_of(tools(2)[0]),
        "changes": [
            {"title": "Change the height the ride needs",
             "edits": [("swap", 'if height > 48 and ticket == "yes":', 'if height > 54 and ticket == "yes":'),
                       ("swap", "elif height == 48:", "elif height == 54:"),
                       ("swap", '    print("Exactly 48. Ask staff.")', '    print("Exactly 54. Ask staff.")')],
             "say": "The number 48 is in three lines: two comparisons and one message. Change all "
                    "three. If you change only the first line, a rider who is exactly 54 inches "
                    "tall is told <code>Not cleared to ride.</code>",
             "stdin": "54\nyes\n",
             "expect": ["Exactly 54. Ask staff."],
             "proofs": [{"edits": [("swap", 'if height > 48 and ticket == "yes":',
                                    'if height > 54 and ticket == "yes":')],
                         "stdin": "54\nyes\n", "expect": ["Not cleared to ride."]}]},
            {"title": "Change what the program says",
             "edits": [("swap", '    print("Cleared to ride.")', '    print("You are cleared. Enjoy the ride!")')],
             "say": "Only the words inside the quote marks change. The gate makes the same "
                    "comparisons as before.",
             "stdin": "60\nyes\n",
             "expect": ["You are cleared. Enjoy the ride!"]},
            {"title": "Add a fourth message",
             "edits": [("add", '    print("Exactly 48. Ask staff.")',
                        'elif height < 36:\n    print("Try the small rides first.")')],
             "say": "The new <code>elif</code> starts at the left edge, in line with "
                    "<code>if</code> and <code>else</code>. Its <code>print</code> is one "
                    "indentation level in. A rider who is 30 inches tall now gets the new message. "
                    "A rider who is 40 inches tall still gets <code>Not cleared to ride.</code>",
             "stdin": "30\nno\n",
             "expect": ["Try the small rides first."],
             "proofs": [{"stdin": "40\nno\n", "expect": ["Not cleared to ride."]}]},
        ],
        "ideas": ["ask for the rider's age too, and only clear riders who are 8 or older",
                  "ask the same questions for three riders, one after another",
                  "when a rider is too short, print how many more inches the rider needs"],
    },
    {
        "id": "p03", "num": 3, "kind": "terminal",
        "title": "The ride log",
        "what": "The program has a list of eight rider heights. A <code>for</code> loop goes "
                "through the list once. It counts the riders taller than 48 inches and finds the "
                "tallest and the shortest. The last two lines check the answers with "
                "<code>max</code>, <code>min</code>, <code>len</code>, and <code>sum</code>.",
        "gem": "It goes through a list of rider heights, counts how many are taller than 48 "
               "inches, and finds the tallest and the shortest.",
        "code": lambda: tools(3)[0]["code"],
        "cfg": lambda: run_of(tools(3)[0]),
        "expect": ["5 of 8 riders cleared."],
        "changes": [
            {"title": "Use your own list of heights",
             "edits": [("swap", "heights = [52, 47, 61, 44, 58, 49, 39, 55]",
                        "heights = [50, 63, 41, 57, 48, 66]")],
             "say": "The list can be any length. The program never says 8. It asks "
                    "<code>len(heights)</code> how many heights there are. With these six heights "
                    "the first line printed is <code>4 of 6 riders cleared.</code>",
             "expect": ["4 of 6 riders cleared."]},
            {"title": "Change the height the ride needs",
             "edits": [("swap", "    if h > 48:", "    if h > 54:")],
             "say": "With the list of eight heights, the count goes down from 5 to 3, because "
                    "only 61, 58, and 55 are greater than 54.",
             "expect": ["3 of 8 riders cleared."]},
            {"title": "Print the average height",
             "edits": [("end", 'print(f"The average height is {sum(heights) / len(heights)}.")')],
             "say": "<code>sum(heights)</code> is the total and <code>len(heights)</code> is how "
                    "many heights there are. The total divided by how many is the average. With "
                    "the list of eight heights it prints 50.625.",
             "expect": ["The average height is 50.625."]},
        ],
        "ideas": ["print one row of stars for each rider, one star for every 10 inches of height",
                  "also count how many riders are shorter than 45 inches",
                  "add a second list with eight names, and print each name next to its height"],
    },
    {
        "id": "p04", "num": 4, "kind": "terminal",
        "title": "Rock paper scissors, first to three",
        "what": "You play rock paper scissors against the computer. The computer picks its move "
                "at random. The match goes on until you or the computer has won three rounds.",
        "gem": "It is a rock paper scissors game in the terminal. I play against the computer "
               "until one of us has won three rounds.",
        "code": lambda: tools(4)[0]["code"],
        "cfg": lambda: run_of(tools(4)[0]),
        "run_note": "The computer picks at random, so your run will be different.",
        "changes": [
            {"title": "Play first to five",
             "edits": [("swap", "while your_wins < 3 and computer_wins < 3:",
                        "while your_wins < 5 and computer_wins < 5:")],
             "say": "The match now ends when one side has won five rounds. Change both 3s. If you "
                    "change only one, the match can still end when the other side has won three.",
             "expect": ["Final score"]},
            {"title": "Change what the program says",
             "edits": [("swap", '        print("The computer wins.")',
                        '        print("The computer wins this round. Try again!")')],
             "say": "Only the words inside the quote marks change. There is a different line near "
                    "the end, <code>The computer wins the match.</code> Leave that one as it is.",
             "expect": ["The computer wins this round. Try again!"]},
            {"title": "Add a line to the end of the match",
             "edits": [("add", 'print(f"Rounds played: {round_number}")',
                        'print(f"You won {your_wins} of {round_number} rounds.")')],
             "say": "The new line uses two variables the program already keeps: "
                    "<code>your_wins</code> and <code>round_number</code>. It starts at the left "
                    "edge, so it runs once, after the match is over.",
             "expect": ["rounds."]},
        ],
        "ideas": ["add two more moves, lizard and Spock",
                  "ask for my name at the start, and use my name in the score line",
                  "when a match ends, ask if I want to play another match"],
    },
    {
        "id": "p05", "num": 5, "kind": "terminal",
        "title": "Three functions: total, tallest, average",
        "what": "The program has three functions. Each one takes a list of numbers and returns "
                "one answer: the total, the tallest, or the average. The last three lines call "
                "the functions and print what they return.",
        "gem": "It has three functions that take a list of numbers and return the total, the "
               "tallest, and the average.",
        "code": session5_program,
        "cfg": lambda: {"run": "py"},
        "expect": ["average_of says 52.4"],
        "changes": [
            {"title": "Use your own list of numbers",
             "edits": [("swap", "heights = [52, 47, 61, 44, 58]", "heights = [10, 20, 30, 40]")],
             "say": "The functions work on any list of numbers. With this list the total is 100, "
                    "the tallest is 40, and the average is 25.0.",
             "expect": ["total_of says 100,", "tallest_of says 40,", "average_of says 25.0"]},
            {"title": "Write a fourth function, shortest_of",
             "edits": [("gap", "    return tallest",
                        "def shortest_of(numbers):\n    shortest = numbers[0]\n    for n in numbers:\n"
                        "        if n < shortest:\n            shortest = n\n    return shortest"),
                       ("end", 'print(f"shortest_of says {shortest_of(heights)}, min says {min(heights)}")')],
             "say": "<code>shortest_of</code> is <code>tallest_of</code> with two things changed. It "
                    "starts from the first number in the list, <code>numbers[0]</code>, and its "
                    "gate uses <code>&lt;</code> where <code>tallest_of</code> uses "
                    "<code>&gt;</code>. The new <code>def</code> starts at the left edge, after "
                    "the <code>return</code> line of <code>tallest_of</code>.",
             "expect": ["shortest_of says 44, min says 44"]},
            {"title": "Round the average",
             "edits": [("swap", 'print(f"average_of says {average_of(heights)}")',
                        'print(f"average_of says {round(average_of(heights))}")')],
             "say": "<code>round</code> gives the nearest whole number, so the line prints 52 where "
                    "it printed 52.4.",
             "expect": ["average_of says 52\n"]},
        ],
        "ideas": ["add a function that returns how many numbers in the list are greater than the average",
                  "add a function that returns the tallest number minus the shortest number",
                  "ask me to type five heights, and use them in place of the list in the program"],
    },
    {
        "id": "p06", "num": 6, "kind": "window",
        "title": "A Mondrian made of rectangles",
        "what": "The program opens a window and draws a picture made of six tiles with thick "
                "black borders. One function, <code>tile</code>, draws each tile. The picture "
                "stays on screen until you close the window.",
        "gem": "It uses pygame to draw a picture made of coloured rectangles with black borders, "
               "in the style of the painter Mondrian.",
        "code": lambda: tools(6)[0]["code"],
        "cfg": lambda: run_of(tools(6)[0]),
        "changes": [
            {"title": "Change the colour of a tile",
             "edits": [("swap", "tile(RED, 200, 200, 300, 280)", "tile(BLUE, 200, 200, 300, 280)")],
             "say": "The first value in a call to <code>tile</code> is the colour. The other four "
                    "values say where the tile starts and how big it is, so the tile stays where "
                    "it was."},
            {"title": "Make a colour of your own",
             "edits": [("add", "GREEN = (22, 163, 74)", "PURPLE = (124, 58, 237)"),
                       ("swap", "tile(YELLOW, 0, 0, 200, 200)", "tile(PURPLE, 0, 0, 200, 200)")],
             "say": "A colour is three numbers from 0 to 255: how much red, how much green, and "
                    "how much blue. Give your colour a name in capital letters next to the other "
                    "colours, then use the name in a call."},
            {"title": "Make the black borders thicker",
             "edits": [("swap", "    pygame.draw.rect(canvas, BLACK, (x, y, w, h), 10)",
                        "    pygame.draw.rect(canvas, BLACK, (x, y, w, h), 20)")],
             "say": "The last value on this line is how thick the border is. The line is inside "
                    "the function <code>tile</code>, so this one change makes the border thicker "
                    "on all six tiles."},
            {"title": "Cut one tile into two",
             "edits": [("swap", "tile(WHITE, 200, 0, 440, 200)",
                        "tile(WHITE, 200, 0, 220, 200)\ntile(BLUE, 420, 0, 220, 200)")],
             "say": "The old tile was 440 wide. The two new tiles are 220 wide each. The second "
                    "one starts at 420, because 200 + 220 = 420, and its right edge is "
                    "420 + 220 = 640, the right edge of the window.",
             "sums": [(200 + 220, 420), (420 + 220, 640), (220 + 220, 440)]},
        ],
        "ideas": ["draw 4 rows of 4 tiles, and pick the colour of each tile at random",
                  "draw the first letter of my name with tiles",
                  "pick new colours at random every time I run the program"],
    },
    {
        "id": "p07", "num": 7, "kind": "window",
        "title": "A poster made of lines",
        "what": "The program opens a window and draws a poster with lines: a triangle, a square, "
                "a shape with five sides, and a hexagon in the four corners, and eight hexagons "
                "around the middle. The function <code>polygon</code> draws one shape, one side "
                "at a time.",
        "gem": "It uses pygame to draw a poster made of lines: four shapes in the corners and a "
               "ring of hexagons in the middle.",
        "code": lambda: tools(7)[0]["code"],
        "cfg": lambda: run_of(tools(7)[0]),
        "changes": [
            {"title": "Change the shape in a corner",
             "edits": [("swap", "polygon(canvas, colors[0 % 3], 60, 40, 0, 3, 90)",
                        "polygon(canvas, colors[0 % 3], 60, 40, 0, 8, 40)")],
             "say": "The last two values in a call to <code>polygon</code> are the number of sides "
                    "and the length of each side. The triangle in the top left corner becomes a "
                    "shape with 8 sides. A shape with more sides needs a shorter length, or it "
                    "runs off the window."},
            {"title": "Put twelve hexagons in the ring",
             "edits": [("swap", "for i in range(8):", "for i in range(12):"),
                       ("swap", "    x, y, heading = polygon(canvas, colors[i % 3], 320, 240, i * 45, 6, 40)",
                        "    x, y, heading = polygon(canvas, colors[i % 3], 320, 240, i * 30, 6, 40)")],
             "say": "Eight hexagons were 45 degrees apart, because 8 times 45 is 360. Twelve "
                    "hexagons have to be 30 degrees apart, because 12 times 30 is 360. Change both "
                    "numbers.",
             "sums": [(8 * 45, 360), (12 * 30, 360)]},
            {"title": "Change a colour in the list",
             "edits": [("add", "CREAM = (248, 250, 252)", "GREEN = (22, 163, 74)"),
                       ("swap", "colors = [RED, YELLOW, CREAM]", "colors = [RED, YELLOW, GREEN]")],
             "say": "Keep three colours in the list. Each call picks its colour with "
                    "<code>colors[i % 3]</code> or a line like it, and the 3 is the number of "
                    "colours in the list."},
            {"title": "Change the background",
             "edits": [("swap", "BG = (27, 41, 81)", "BG = (0, 0, 0)")],
             "say": "All three numbers at 0 is black. <code>canvas.fill(BG)</code> paints the "
                    "whole picture that colour before any shape is drawn."},
        ],
        "ideas": ["draw a star with five points in the middle of the poster",
                  "make each hexagon in the ring a little bigger than the one before it",
                  "draw a row of ten small squares along the bottom, each in the next colour of the list"],
    },
    {
        "id": "p08", "num": 8, "kind": "terminal",
        "title": "Hangman",
        "what": "A word guessing game. The secret word is shown as blanks, and each correct "
                "letter fills in its blanks. Each wrong letter is a miss and adds one part to the "
                "picture. After six misses the game is over.",
        "gem": "It is a hangman game in the terminal, with a picture made of characters that "
               "grows with each miss.",
        "code": lambda: tools(8)[2]["prefix"] + tools(8)[2]["code"],
        "cfg": lambda: run_of(tools(8)[2]),
        "run_note": "In this run the player types six wrong letters, so every stage of the "
                    "picture is printed.",
        "expect": ["Out of misses. The word was SPYGLASS."],
        "changes": [
            {"title": "Change the secret word",
             "edits": [("swap", 'secret = "SPYGLASS"', 'secret = "ROBOTICS"')],
             "say": "Type the word in capital letters. The program changes every guess to a "
                    "capital letter before it makes a comparison, so a secret word in small "
                    "letters can never be guessed.",
             "stdin": "r\no\nb\nt\ni\nc\ns\n",
             "expect": ["You got it: ROBOTICS"],
             "proofs": [{"edits": [("swap", 'secret = "SPYGLASS"', 'secret = "robotics"')],
                         "stdin": "r\no\nb\nt\ni\nc\ns\n",
                         "expect": ["Out of misses. The word was robotics."]}]},
            {"title": "Show the letters already tried",
             "edits": [("add", '    print(f"misses: {misses} of 6")',
                        '    print(f"letters tried: {guessed}")')],
             "say": "<code>guessed</code> is the string that holds every letter tried so far, "
                    "right or wrong. The new line is one indentation level in, like the line above "
                    "it, so it runs on every turn.",
             "expect": ["letters tried: QWERT"]},
            {"title": "Say more when a guess is right",
             "edits": [("swap", '        print("Yes.")', '        print(f"Yes, {guess} is in the word.")')],
             "say": "The line is now an f-string, so it can print the letter the player typed. "
                    "The <code>f</code> goes before the first quote mark.",
             "stdin": "s\np\ny\ng\nl\na\n",
             "expect": ["Yes, S is in the word.", "You got it: SPYGLASS"]},
        ],
        "ideas": ["pick the secret word at random from a list of ten words",
                  "let the player pick easy or hard at the start: easy allows 6 misses and hard allows 3",
                  "on every turn, print the letters of the alphabet that have not been tried yet"],
    },
    {
        "id": "p09", "num": 9, "kind": "terminal",
        "title": "Tic tac toe with names",
        "what": "A tic tac toe game for two players at one keyboard. The program asks for both "
                "names, shows the board, and takes turns. It stops when a player has three in a "
                "line or the board is full.",
        "gem": "It is a tic tac toe game in the terminal for two players, and it uses the "
               "players' names.",
        "code": lambda: tools(9)[0]["code"],
        "cfg": lambda: run_of(tools(9)[0]),
        "expect": ["Ada wins!"],
        "changes": [
            {"title": "Change the marks",
             "edits": [("swap", 'marks = ["X", "O"]', 'marks = ["#", "@"]'),
                       ("swap", 'name_x = input("Who plays X? ")', 'name_x = input("Who plays #? ")'),
                       ("swap", 'name_o = input("Who plays O? ")', 'name_o = input("Who plays @? ")'),
                       ("swap", '    if move == "X" or move == "O":', '    if move == "#" or move == "@":'),
                       ("swap", 'elif winner(board) == "X":', 'elif winner(board) == "#":')],
             "say": "The marks are written in five lines: the list, the two questions, the gate "
                    "that refuses a typed mark, and the gate that names the winner. Change all "
                    "five. Pick two characters that are not numbers, because the squares are "
                    "numbers.",
             "expect": ["Ada (#), pick a square: 5", "Ada wins!"]},
            {"title": "Print the turn number",
             "edits": [("add", "    name = names[turns % 2]", '    print(f"Turn {turns + 1} of 9")')],
             "say": "<code>turns</code> starts at 0, so the line adds 1 before it prints. The "
                    "first turn prints <code>Turn 1 of 9</code>.",
             "expect": ["Turn 1 of 9"]},
            {"title": "Change the message for a draw",
             "edits": [("swap", '    print("Nobody wins. It is a draw.")', '    print("It is a draw. Play again!")')],
             "say": "Only the words inside the quote marks change. To see the new message you "
                    "have to play a game that fills the board with no three in a line.",
             "stdin": "Ada\nGrace\n5\n1\n2\n8\n3\n7\n4\n6\n9\n",
             "expect": ["It is a draw. Play again!"]},
        ],
        "ideas": ["let one person play against the computer: the computer picks a free square at random",
                  "when a game ends, ask if the players want another game, and keep the score",
                  "let the players choose their own marks at the start"],
    },
    {
        "id": "p10", "num": 10, "kind": "terminal",
        "title": "The message analyser",
        "what": "The program asks for a message and counts how many times each character is in "
                "it, using a dictionary. It prints a chart of stars, names the most common "
                "character, and then prints the message in a code.",
        "gem": "It counts the characters in a message with a dictionary, prints a chart of "
               "stars, and prints the message in a code.",
        "code": lambda: tools(10)[1]["code"],
        "cfg": lambda: run_of(tools(10)[1]),
        "changes": [
            {"title": "Draw the chart with a different character",
             "edits": [("swap", '    print(ch, "*" * counts[ch], counts[ch])',
                        '    print(ch, "#" * counts[ch], counts[ch])')],
             "say": "<code>\"#\" * counts[ch]</code> repeats the character once for each time "
                    "<code>ch</code> was counted.",
             "expect": ["E ##### 5"]},
            {"title": "Add letters to the codebook",
             "edits": [("add", '    "O": "@", "S": "$", "T": "~", "U": "^", "Y": "?",',
                        '    "I": "!", "L": "/", "R": "<",')],
             "say": "Each pair is a letter, a colon, and the character that takes the letter's "
                    "place. Put a comma after every pair. With these three pairs added, the "
                    "message <code>hello robot</code> is printed as <code>=#//@ &lt;@B@~</code>",
             "stdin": "hello robot\n",
             "expect": ["Encoded:  =#//@ <@B@~"]},
            {"title": "Count the characters",
             "edits": [("end", 'print(f"{len(message)} characters, {len(counts)} of them different")')],
             "say": "<code>len(message)</code> counts every character in the message, spaces too. "
                    "<code>len(counts)</code> counts the keys in the dictionary, and there is one "
                    "key for each different character. For the message in the run above it prints "
                    "26 and 11.",
             "expect": ["26 characters, 11 of them different\n"]},
        ],
        "ideas": ["write a function called decode that changes the coded message back, and print what it returns",
                  "count only the letters, and leave the spaces out of the chart",
                  "ask for two messages and print which one has the letter E more times"],
    },
    {
        "id": "p11", "num": 11, "kind": "window",
        "title": "The bouncing ball",
        "what": "The program opens a window. A ball moves and bounces off all four walls, and "
                "passes in front of a grey box in the middle. The terminal shows where the ball "
                "is for the first ten frames.",
        "gem": "It uses pygame to show a ball that bounces off the four walls of the window.",
        "code": lambda: tools(11)[0]["code"],
        "cfg": lambda: run_of(tools(11)[0]),
        "changes": [
            {"title": "Slow the ball down",
             "edits": [("swap", "SPEED_X = 12", "SPEED_X = 4")],
             "say": "<code>SPEED_X</code> is how far the ball moves across the window on each "
                    "frame. A smaller number is a slower ball. <code>SPEED_Y</code> does the same "
                    "for up and down.",
             "expect": ["frame 1: x = 324, y = 247"]},
            {"title": "Make the ball bigger",
             "edits": [("swap", "R = 20", "R = 40")],
             "say": "<code>R</code> is the radius of the ball. The four gates that turn the ball "
                    "around use <code>R</code> too, so a bigger ball still turns around when its "
                    "edge reaches a wall."},
            {"title": "Change the colour of the ball",
             "edits": [("swap", "BALL = (252, 211, 77)", "BALL = (220, 38, 38)")],
             "say": "The three numbers are how much red, green, and blue. This colour is red. "
                    "<code>BG</code> and <code>BOX</code> change the background and the box the "
                    "same way."},
            {"title": "Leave a trail",
             "edits": [("off", "    screen.fill(BG)")],
             "say": "<code>screen.fill(BG)</code> paints over the whole window on every frame, "
                    "before the box and the ball are drawn. With a <code>#</code> in front, Python "
                    "skips the line, so every ball drawn so far stays on screen. The background is "
                    "black, because nothing paints it with <code>BG</code> any more."},
        ],
        "ideas": ["add a second ball with its own speed and its own colour",
                  "change the colour of the ball every time it hits a wall",
                  "count the bounces, and print the count in the terminal each time the ball hits a wall"],
    },
    {
        "id": "p12", "num": 12, "kind": "window",
        "title": "Coin grab",
        "what": "A game in a window. Click the stick figure to pick it up, move the mouse to "
                "carry it, and click again to put it down. Each time the figure touches the "
                "coin, the coin jumps to a new spot and the score in the terminal goes up by 1. "
                "At 10 coins the window turns green and you win.",
        "gem": "It is a pygame game. I carry a stick figure with the mouse and touch a coin to "
               "score. I win at 10 coins.",
        "code": lambda: tools(12)[0]["code"],
        "cfg": lambda: run_of(tools(12)[0]),
        "run_note": "In this run the figure is picked up and carried to the coin again and "
                    "again until the game is won.",
        "expect": ["You win with 10 coins."],
        "changes": [
            {"title": "Win at 5 coins",
             "edits": [("swap", "GOAL = 10", "GOAL = 5")],
             "say": "<code>GOAL</code> is the number of coins that wins the game. It is one of "
                    "the main variables at the top, so this is the only line to change.",
             "expect": ["You win with 5 coins."]},
            {"title": "Make the coin bigger or smaller",
             "edits": [("swap", "COIN_SIZE = 30", "COIN_SIZE = 60")],
             "say": "A bigger coin is easier to touch. A smaller coin, such as 15, is harder. "
                    "The two lines that move the coin use <code>COIN_SIZE</code> too, so the "
                    "whole coin stays inside the window."},
            {"title": "Make each coin worth 2",
             "edits": [("swap", "        score = score + 1", "        score = score + 2")],
             "say": "The score goes up by 2 on each touch, so the game is won after 5 touches.",
             "expect": ["score 2\n", "You win with 10 coins."]},
            {"title": "Fill in the head of the stick figure",
             "edits": [("swap", "    pygame.draw.circle(screen, PLAYER, (x, y + 10), 10, 3)",
                        "    pygame.draw.circle(screen, PLAYER, (x, y + 10), 10)")],
             "say": "The last value, 3, was how thick the line of the circle is. With that value "
                    "taken out, pygame fills the circle in. Take out the comma in front of it "
                    "too."},
            {"title": "Change the colour of the coin",
             "edits": [("swap", "COIN = (252, 211, 77)", "COIN = (37, 99, 235)")],
             "say": "The three numbers are how much red, green, and blue. This colour is blue. "
                    "<code>BG</code>, <code>PLAYER</code>, and <code>WIN</code> change the "
                    "background, the stick figure, and the winning colour the same way."},
        ],
        "ideas": ["add a red square that takes 1 away from the score when the figure touches it",
                  "make the coin a little smaller each time it is grabbed",
                  "count the frames, and print how many seconds it took to win"],
    },
    {
        "id": "p13", "num": 12, "kind": "window",
        "title": "Coin grab, the longer game",
        "label": "three coins and a time limit",
        "what": "The same game with three coins, kept in a list, and a time limit of 30 "
                "seconds. If the time runs out before you have 10 coins, the window turns red.",
        "gem": "It is a pygame game. I carry a stick figure with the mouse and touch coins to "
               "score. There are three coins and a time limit of 30 seconds.",
        "code": lambda: tools(12)[1]["code"],
        "cfg": lambda: run_of(tools(12)[1]),
        "run_note": "In this run the figure grabs 4 coins and then stays still until the time "
                    "runs out.",
        "expect": ["Time is up. You got 4 coins."],
        "changes": [
            {"title": "Change the time limit",
             "edits": [("swap", "SECONDS = 30", "SECONDS = 15")],
             "say": "<code>SECONDS</code> is how long the player has. The gate near the end of "
                    "the loop compares the frame counter with <code>SECONDS * FPS</code>, so this "
                    "is the only line to change.",
             "expect": ["Time is up. You got 4 coins."]},
            {"title": "Add a fourth coin",
             "edits": [("add", "    pygame.Rect(500, 300, COIN_SIZE, COIN_SIZE),",
                        "    pygame.Rect(300, 50, COIN_SIZE, COIN_SIZE),")],
             "say": "Each line in the list is one coin: where it starts and how big it is. Both "
                    "<code>for coin in coins:</code> loops go through the whole list, so the new "
                    "coin is drawn and can be grabbed with no other change."},
            {"title": "Need more coins to win",
             "edits": [("swap", "GOAL = 10", "GOAL = 20")],
             "say": "<code>GOAL</code> is the number of coins that wins the game. A higher "
                    "goal makes the game harder, because the time limit stays at 30 seconds."},
        ],
        "ideas": ["add a second kind of coin, drawn in another colour, that is worth 3",
                  "give the player 5 more seconds for every coin grabbed",
                  "print how many seconds are left, once every second"],
    },
]


# ------------------------------------------------------------------ running

MAX_LINE = 80


def lines_of(text):
    return text.split("\n")


def find_once(program, old, tag):
    """The index of the first line of old in program. old must be whole lines, found once."""
    have, want = lines_of(program), lines_of(old)
    hits = [i for i in range(len(have) - len(want) + 1) if have[i:i + len(want)] == want]
    assert len(hits) == 1, "%s: %r is in the program %d times, not once" % (tag, old, len(hits))
    return hits[0]


def apply(program, edits, tag):
    """Make each edit to the program, in order, and return the changed program."""
    for e in edits:
        kind = e[0]
        if kind == "end":
            program = program + "\n" + e[1]
            continue
        have = lines_of(program)
        at = find_once(program, e[1], tag)
        size = len(lines_of(e[1]))
        if kind == "swap":
            new = lines_of(e[2])
        elif kind == "add":
            new = have[at:at + size] + lines_of(e[2])
        elif kind == "gap":
            new = have[at:at + size] + [""] + lines_of(e[2])
        elif kind == "off":
            new = [off_line(ln) for ln in have[at:at + size]]
        else:
            raise AssertionError(tag + ": unknown edit " + kind)
        program = "\n".join(have[:at] + new + have[at + size:])
    return program


def off_line(ln):
    """The line with a # and a space in front of its code, after the indentation."""
    body = ln.lstrip(" ")
    return ln[:len(ln) - len(body)] + "# " + body


def run(code, cfg, tag, stdin=None):
    """Run a program the way its session page runs it. It must end without an error."""
    chunk = dict(cfg, code=code)
    if stdin is not None:
        chunk["stdin"] = stdin
    out, _ = render.verify(chunk, tag)
    assert render.VERIFY_LOG[-1][2] == "rc=0" and "Traceback" not in out, tag + " ended with an error:\n" + out
    return out


def check(out, expect, tag):
    for text in expect or []:
        assert text in out + "\n", "%s: the run does not print %r:\n%s" % (tag, text, out)


def build(p):
    """Run a project and every change listed under it; return what the page needs."""
    code = p["code"]()
    cfg = p["cfg"]()
    tag = "s%02d-show-%s" % (p["num"], p["id"])
    out = run(code, cfg, tag)
    check(out, p.get("expect"), tag)
    assert len(p["changes"]) >= 3 and len(p["ideas"]) == 3, tag
    changed = []
    for i, c in enumerate(p["changes"], 1):
        ctag = "%s-change%d" % (tag, i)
        new_code = apply(code, c["edits"], ctag)
        assert new_code != code, ctag
        # a line a student types is no longer than the longest line already in the course's builds
        for e in c["edits"]:
            for ln in lines_of(e[-1]):
                assert len(ln) <= MAX_LINE, "%s: a line of %d characters: %s" % (ctag, len(ln), ln)
        got = run(new_code, cfg, ctag, c.get("stdin"))
        check(got, c.get("expect"), ctag)
        for a, b in c.get("sums", []):
            assert a == b, "%s: arithmetic in the sentence is wrong, %r is not %r" % (ctag, a, b)
        for j, pr in enumerate(c.get("proofs", []), 1):
            ptag = "%s-proof%d" % (ctag, j)
            got = run(apply(code, pr.get("edits", c["edits"]), ptag), cfg, ptag, pr.get("stdin"))
            check(got, pr["expect"], ptag)
        changed.append(new_code)
    return code, out, changed


# ------------------------------------------------------------------ the page

def esc(text):
    return html.escape(text, quote=False)


def fname(p):
    return "Jonathan_session%02d.py" % p["num"]


def fold(idx, show, hide, inner):
    return '<div class="fold">' + render.toggle(idx, show, hide, inner) + '</div>'


def copy_button(target, label):
    return ('<button class="copy" type="button" data-copy="' + target + '" data-label="'
            + label + '">' + label + '</button>')


WINDOW_RULE = ("Keep the one loop that starts with while running: and print any words in the "
               "terminal. Do not use pygame.font.")


def prompt_text(p):
    """The prompt a student pastes into Gemini, with a blank for the change they want."""
    rules = ["Give me my whole program back with the change in it.",
             "Put the comment # NEW at the end of every line you add or change.",
             "Change as few lines as you can. Leave all the other lines as they are.",
             "Use only the kinds of lines my program already has. Do not use break, continue, "
             "while True, try, class, lambda, or global, and do not import anything new."]
    if p["kind"] == "window":
        rules.append(WINDOW_RULE)
    rules.append("After the program, explain each # NEW line in one short sentence that a "
                 "fifth grader can read.")
    return ("I am learning Python in a beginner class. My program is below. " + p["gem"] + "\n\n"
            "I want to change one thing: ____\n\n"
            "Rules for your answer:\n"
            + "\n".join("%d. %s" % (i, r) for i, r in enumerate(rules, 1))
            + "\n\nMy program:")


EXPLAIN_PROMPT = ("I do not understand this line of the program you gave me. Explain it again "
                  "in simpler words, and say what would happen if the line was not there.\n\n"
                  "The line:")
ERROR_PROMPT = ("When I run the program you gave me, I get the error below. Fix only what "
                "causes the error. Give me the whole program back, put the comment # NEW at the "
                "end of every line you change, and tell me in one sentence what was wrong.\n\n"
                "The error:")


def edit_html(e, context):
    """One edit as the student does it: the line to find, then what to type."""
    kind = e[0]
    many = lambda text: len(lines_of(text)) > 1
    if kind == "end":
        return ('<p>Add ' + ("these lines" if many(e[1]) else "this line")
                + ' at the end of the program, at the left edge:</p>' + render.code_block(e[1], context))
    find = ('<p>Find ' + ("these lines" if many(e[1]) else "this line") + ':</p>'
            + render.code_block(e[1], context))
    if kind == "swap":
        word = "these lines" if many(e[2]) else "this line"
        return find + '<p>Type ' + word + ' in its place:</p>' + render.code_block(e[2], context)
    if kind == "add":
        word = "these lines" if many(e[2]) else "this line"
        return find + '<p>Add ' + word + ' under it:</p>' + render.code_block(e[2], context)
    if kind == "gap":
        return (find + '<p>Leave one empty line under it, then add these lines:</p>'
                + render.code_block(e[2], context))
    if kind == "off":
        new = "\n".join(off_line(ln) for ln in lines_of(e[1]))
        return (find + '<p>Type a <code>#</code> and a space in front of it:</p>'
                + render.code_block(new, context))
    raise AssertionError(kind)


def project_html(p):
    code, out, changed = build(p)
    pid = p["id"]
    where = "runs in the terminal" if p["kind"] == "terminal" else "opens a window"
    b = ['<section class="project" id="' + pid + '">']
    b.append('<p class="chunk-no">Session ' + str(p["num"]) + ' &middot; ' + where + '</p>')
    b.append('<h2>' + esc(p["title"]) + '</h2>')
    b.append('<p>' + p["what"] + '</p>')

    # 1. the whole program
    key = ['<p>Copy the program into a new file in VS Code. Save the file as <code>'
           + fname(p) + '</code>, with your own first name in place of Jonathan. Run it before '
           'you change anything.'
           + (' Close the window with its own close button.' if p["kind"] == "window" else '')
           + '</p>']
    key.append(copy_button(pid + "-code", "Copy the program"))
    key.append('<div id="' + pid + '-code">' + render.code_block(code) + '</div>')
    label = "What one run prints" if p["kind"] == "terminal" else "What the terminal shows on one run"
    run_inner = (('<p>' + p["run_note"] + '</p>') if p.get("run_note") else '') + render.out_block(out, label)
    key.append('<div class="inner">' + render.toggle(pid + "-run", "Show one run of the program",
                                                     "Hide the run", run_inner) + '</div>')
    b.append(fold(pid + "-key", "1. Show the whole program", "1. Hide the whole program", "".join(key)))

    # 2. where it can be changed by hand
    chg = ['<p>Make one change, then run the program. One change per run: if the program '
           'stops working, you know which change did it.</p>']
    for i, c in enumerate(p["changes"], 1):
        chg.append('<div class="chg"><p class="lbl">Change ' + str(i) + '</p><h3>' + esc(c["title"]) + '</h3>')
        for e in c["edits"]:
            chg.append(edit_html(e, changed[i - 1]))
        chg.append('<p><b>What changes:</b> ' + c["say"] + '</p></div>')
    b.append(fold(pid + "-chg", "2. Show where you can change it", "2. Hide where you can change it",
                  "".join(chg)))

    # 3. a prompt for Gemini
    ask = ['<p>Use this for a change that needs new lines you do not know how to write. Copy '
           'the prompt and paste it into Gemini. In place of <code>____</code>, type the one '
           'thing you want to change. Then paste your whole program under the last line of the '
           'prompt, <code>My program:</code>, and send it.</p>']
    ask.append(copy_button(pid + "-prompt", "Copy the prompt"))
    ask.append('<pre class="prompt" id="' + pid + '-prompt">' + esc(prompt_text(p)) + '</pre>')
    ask.append('<p><b>Ideas for the blank:</b></p><ul>'
               + "".join('<li>' + esc(idea) + '</li>' for idea in p["ideas"]) + '</ul>')
    ask.append('<p>When Gemini answers, read every line marked <code># NEW</code> before you '
               'run anything. The steps are in <a href="#gemini">Working with Gemini</a> near '
               'the top of this page.</p>')
    b.append(fold(pid + "-ask", "3. Show a prompt for Gemini", "3. Hide the prompt for Gemini",
                  "".join(ask)))
    b.append('</section>')
    return "".join(b)


def showcase_page():
    b = ['<header class="top"><div class="wrap">'
         '<p class="eyebrow">Beyond Vibe Coding &middot; Beginner &middot; Showcase session</p>'
         '<h1>' + esc(TITLE) + '</h1><p class="sub">' + esc(SUBTITLE) + '</p><div class="dates">'
         '<span class="pill"><b>Monday section</b> ' + DATE + '</span>'
         '<span class="pill"><b>Friday section</b> ' + DATE + '</span>'
         '<span class="pill"><b>Length</b> 90 minutes</span>'
         '<span class="pill"><b>Projects</b> ' + str(len(PROJECTS)) + '</span>'
         '</div></div></header>']
    b.append('<main><div class="wrap">')

    b.append('<section><h2>How to use this page</h2>'
             '<p>Every project you built in sessions 1 to 12 is on this page as a finished '
             'program. Your job today is to take one of them and change it, so that the program '
             'you show your family is your own.</p><ol>'
             '<li>Pick one project from the list below.</li>'
             '<li>Open <b>1. Show the whole program</b>. Copy the program into a new file in '
             'VS Code and run it, so you know it works before you change it.</li>'
             '<li>Open <b>2. Show where you can change it</b>. Each change names the line to '
             'find and what to type. Make one change, then run the program.</li>'
             '<li>For a bigger change, open <b>3. Show a prompt for Gemini</b>.</li>'
             '<li>Practise showing your program. The last part of this page says how.</li>'
             '</ol></section>')

    b.append('<section><h2>Pick a project</h2><div class="picks">')
    for p in PROJECTS:
        where = "runs in the terminal" if p["kind"] == "terminal" else "opens a window"
        b.append('<a href="#' + p["id"] + '">' + esc(p["title"]) + '<span>Session ' + str(p["num"])
                 + ' &middot; ' + where + ((' &middot; ' + p["label"]) if p.get("label") else '')
                 + '</span></a>')
    b.append('</div></section>')

    b.append('<section class="hinge" id="gemini"><h2>Working with Gemini</h2>'
             '<p>Gemini can write code that does not run, and code that you cannot read. You are '
             'the one who shows the program, so you need to be able to say what every line in it '
             'does. The prompt under each project asks Gemini to change as little as it can, to '
             'mark every line it adds or changes with the comment <code># NEW</code>, and to '
             'explain each of those lines.</p><ol>'
             '<li>Ask for one change at a time.</li>'
             '<li>Paste your own program under the prompt, the way it is in your file right now. '
             'In VS Code, click in your program, select all of it, and copy it.</li>'
             '<li>Read every line marked <code># NEW</code>, and the sentence Gemini wrote about '
             'it, before you run anything.</li>'
             '<li>Copy the program Gemini gave you into your file, in place of the old program, '
             'and run it.</li>'
             '<li>If the new program does not work and you cannot fix it, copy the whole program '
             'from this page again and start over.</li></ol>'
             '<h3>If you cannot say what a line does</h3>'
             '<p>Send this, with the line pasted under it.</p>'
             + copy_button("ask-explain", "Copy the prompt")
             + '<pre class="prompt" id="ask-explain">' + esc(EXPLAIN_PROMPT) + '</pre>'
             '<h3>If the program stops with an error</h3>'
             '<p>Send this, with the whole error message from the terminal pasted under it.</p>'
             + copy_button("ask-error", "Copy the prompt")
             + '<pre class="prompt" id="ask-error">' + esc(ERROR_PROMPT) + '</pre>'
             '</section>')

    for p in PROJECTS:
        b.append(project_html(p))

    b.append('<section class="opener" id="show"><h2>When you show your project</h2>'
             '<p>Do these three things, in this order. Practise them twice with the person next '
             'to you.</p><ol>'
             '<li><b>Run.</b> Start the program and say in one sentence what it is.</li>'
             '<li><b>Point.</b> Show one line you changed and read it out loud.</li>'
             '<li><b>Tell.</b> Say what the program does now that it did not do before.</li>'
             '</ol></section>')

    b.append('</div></main>')
    b.append('<nav class="pager"><span></span><a href="' + render.link("beginner_semester_hub")
             + '">Course home</a><span></span></nav>')
    b.append('<footer><div class="wrap"><p>Beyond Vibe Coding, beginner semester, Fall 2026. '
             'The showcase page, written by a generator in <code>build/</code>. Every program on '
             'this page is the one on its session page, and every program and every change listed '
             'under it was run when the site was built.</p></div></footer>')
    return "".join(b)
