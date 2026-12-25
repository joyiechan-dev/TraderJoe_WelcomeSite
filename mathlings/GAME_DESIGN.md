# Mathlings: game design document

**Version 1.0, December 2026.** This document describes the working prototype in `mathlings/index.html`. It is written so that an artist, a developer or an AI tool (such as Higgsfield) can rebuild the graphics and mechanics without guessing.

---

## 1. The game in one page

**Mathlings** is a cute, gentle creature-collecting game for kids aged 6–10 who are learning abacus and mental math. Kids travel across nine Canadian-themed levels with a team of critters. **There is no fighting.** Every wild critter has a problem (it is lost, stuck, cold, scared or lonely), and your buddy helps it by solving math: answer right and your buddy uses a helping move, answer fast and it is a super help. When the critter's happy meter is full, it is happy again and wants to be friends.

**The key feature is invisible mode.** Numbers flash one at a time and vanish, so the child must picture the abacus beads in their head, the same skill as the "Invisible" (mental abacus) worksheets. The flash speed adjusts to each child automatically.

| | |
|---|---|
| Players | Kids 6–10 learning abacus / mental arithmetic. A child in school grade 3 can already handle every level. |
| Platform | Web page, tablet first, also phone and laptop. Works offline once loaded, with no account. |
| Session | About 10 minutes a day: the daily quest is helping 5 critters (about 15–20 problems). |
| Business model | None. No ads, no paywall, no in-game purchases, no chat. |
| Tone | Bright, cute, encouraging. No fighting or hurting. Mistakes never cost anything; a tired team just takes a "nap time". |

### Design principles
1. **Math is how you help.** Every helping move is a problem. There is no way to help without doing math, and nothing in the game is bought. Critters are never hit, hurt or beaten.
2. **Invisible first.** Mental abacus is the end goal, so invisible mode is available on every level and rewards double XP.
3. **No pressure, but speed is rewarded.** There is no hard time limit. Fast answers are super helps; slow or wrong ones just make your buddy a little tired.
4. **Mistakes teach.** A wrong answer shows the right answer with a short strategy, and that problem comes back two turns later.
5. **Short daily habit.** A daily quest and streak, with a gentle break reminder after 20 minutes.
6. **Original world.** All critters, places and art are original. Do not copy characters, names or visual designs from existing franchises.

---

## 1b. Story mode (the main way to play)

Kids found the helper arena hard to follow (elements, energy, a speed bar, team switching, bead tossing). Story mode is now the big **Play: help a friend** button. The arena and explore modes stay as extra games.

- A critter (never your own buddy) has an everyday problem, shown as one or two short sentences in a speech bubble, for example "Sprig baked 9 cookies. The family ate 4. How many cookies are left?"
- **🔊 Read it to me** reads the problem aloud, for kids who are still learning to read.
- Small numbers come with pictures to count: two piles for adding, crossed-out items for taking away, boxes of items for times, a row of items for sharing.
- Three big answer buttons. No timer, no energy, no elements.
- Wrong answer: that button greys out. First miss gives a clue ("Take some away: 9 − 4 = ?"). Second miss shows the full working (the same tips as the arena). The problem stays until the child picks the right answer.
- Solve 3 problems and the critter becomes your friend (card added). Counts toward the daily quest and opening the next level.
- Everyday themes: apples, school bus, hockey goals, stickers, reading pages, fish at the dock, cookies, pancakes with maple syrup, balloons, ducks, crayons, snowballs, egg boxes, cupcakes, oranges, tulips, sharing cookies, soccer teams, strawberries, class-trip vans, trading cards (Level 4 columns) and shopping with dollars (Level 9 decimals).

## 1c. The Calgary map and secret missions

The map is a cartoon map of Calgary, north at the top: the Rocky Mountains in the west, the Bow River running from the mountains through downtown, the Elbow River and Glenmore Reservoir, Nose Hill, Fish Creek's forest along the south, the downtown skyline with Calgary Tower, the Peace Bridge, a ski jump, the Stampede tent, Deerfoot Trail and the ring road.

| Level | Place |
|---|---|
| 1 | Nose Hill Park |
| 2 | Prince's Island Park |
| 3 | Fish Creek Park |
| 4 | Calgary Tower |
| 5 | Olympic Ski Hill |
| 6 | Glenmore Reservoir |
| 7 | Rocky Mountains |
| 8 | Bow River Mist |
| 9 | Kensington Shops |

**Secret missions:** faint twinkles (✨) hide on the map. Tapping one reveals a themed 3-problem mission. Each new level reveals one more. Winning gives a sticker, shown under "Your team" (found ones show their sticker on the map), plus team XP and a daily-quest point. Problems use the child's highest open level.

| Sticker | Mission | Appears at |
|---|---|---|
| 🥞 | Stampede Pancake Breakfast | Level 1 |
| 🚋 | C-Train Ride | Level 2 |
| ⛄ | Chinook Wind (melting snowmen) | Level 3 |
| 🎈 | Hot Air Balloons | Level 4 |
| 🦕 | Dinosaur Dig | Level 5 |
| 🏒 | Pond Hockey | Level 6 |

## 1d. My Farm (small daily missions)

The **🌱 My Farm** button under the map opens the buddy's own farm. It is our own art: a red barn, hen house, market stall, mountains, six soil plots and the team critters wandering around. Every action takes one quick story problem in a pop-up, with pictures, read-aloud, 3 answer buttons and the same clue-then-tip help. Problems match the level picked on the map.

- **Plant:** tap an empty plot and pick a seed: carrot 🥕 (2 coins), corn 🌽 (3), strawberry 🍓 (4), sunflower 🌻 (3) or pumpkin 🎃 (6). Solve a planting problem.
- **Water:** tap a growing plant and solve a watering problem. It jumps half its grow time. Crops grow by themselves in 45 seconds to 2 minutes, with a timer on the plot.
- **Harvest:** when a plot says "Pick me!", tap it. No problem needed, it's the reward moment. Crops go into the basket.
- **Hen house:** solve a problem to get 2–4 eggs 🥚. The hens rest for 90 seconds after.
- **Market:** sell the whole basket with one problem. Eggs are 2 coins each; crops 2–10 coins.
- **Today's farm jobs:** 3 random small missions a day: plant 2 crops, water 3 times, harvest 2, feed the hens, sell at the market, buy from the shop. Each job is worth 5 coins and a daily-quest point. Finishing all three gives a 15-coin bonus and a trophy.
- **Farm shop:** flower bed, apple tree, beehive, critter house (more team critters visit), scarecrow, duck pond and Ferris wheel (60 coins). Bought items appear on the farm.
- A new farm starts with 15 coins. The first visit shows a 5-step "how to play".

## 2. How a child plays (core loops)

### Daily loop
1. Open the game, see the map and today's quest (0/5 critters helped).
2. Pick a level, set invisible mode on or off, tap **Help a wild critter** or **Go exploring**.
3. Help critters, befriend them, collect ghost cards, level up the team.
4. After helping 5: "Daily quest done!" and the day streak goes up.

### Helping loop
```
A wild critter has a problem ("Wild Maplit is lost and can't find home!")
  -> child picks which teammate helps (elements matter)
  -> problem appears (or flashes, in invisible mode)
  -> child types the answer and taps Help!
       right + fast  -> super help: big boost to the critter's happy meter
       right         -> helping move: the happy meter fills
       right + slow  -> the meter fills, but the critter got a bit more worried and your buddy gets a little tired
       wrong         -> "Not quite!", hint shown, your buddy gets a little tired
  -> repeat until the happy meter is full (helped!) or the whole team needs a nap
Helped -> XP, the critter wants to be friends, possible ghost card, possible level unlock
```
Problems a critter can have: lost its way home, stuck in a bramble patch, dropped its acorns or pebbles, its night-light or campfire went out, scared of the thunder, too hot or too cold, its snow fort melted, feeling lonely, lost its favourite toy, stuck up a tree.

---

## 3. Curriculum: the nine levels

Levels follow the abacus worksheets (2 Digit 3/4 Teams Invisible, 3×1, 2×2, 1-digit division, decimals). Always say **Level**, never "Grade".

| Level | Place | What kids solve | Problem rules |
|---|---|---|---|
| 1 | Nose Hill Park | Adding and taking away up to 10 | + : sum ≤ 10. − : start ≤ 10. |
| 2 | Prince's Island Park | Up to 20 | + : sums 11–20 (crosses ten). − : 11–20 minus 2–10. |
| 3 | Fish Creek Park | Two-digit + and − | First 3 critters helped: no carrying or borrowing. Then any 2-digit, answers 0–99. |
| 4 | Calgary Tower | Columns of three 2-digit numbers mixing + and − ("3 Teams") | Each row 10–99. Running total never goes below 0. About 40% of rows are minus. |
| 5 | Olympic Ski Hill | Times tables, then 3-digit × 1-digit | First 2 critters helped: ×2, ×5, ×10 and ×2–5. Then all tables to 10×10 and 101–999 × 2–9. |
| 6 | Glenmore Reservoir | Division by a 1-digit number | First 2 critters helped: 2-digit ÷ 1-digit. Then 2÷1, 3÷1 and 4÷1 digits. Always divides evenly. Divisor 2–9. |
| 7 | Rocky Mountains | 2-digit × 2-digit, 3÷1 and 4÷1, four-number columns ("4 Teams") | 12–99 × 12–99; 101–999 × 2–9. |
| 8 | Bow River Mist | Invisible abacus, always on | Same problems as Level 7, plus 2-digit + and −. Columns of 3 or 4 rows. |
| 9 | Kensington Shops | Decimals | Amounts 1.00–99.99 with 2 decimal places, + and −, answer never below 0. About half end in 0 (like 96.30). |

**Unlocking:** each level opens after **helping 4 critters** on the level before. At the start, a child can instead choose **All levels**, which opens everything and turns invisible mode on.

**Which problem appears** depends on two things: the level, and the element of the critter that is helping (section 5). Example: on Level 7, a Fire critter gets 3×1 or 2×2 multiplication; an Ice critter gets 3÷1 or 4÷1 division.

| Element | Levels 1–3 | Levels 4–7 | Level 8 | Level 9 |
|---|---|---|---|---|
| Leaf (+) | Level's adding | 2-digit adding | 2-digit adding, flashed as a column | Decimal adding |
| Water (−) | Level's taking away | 2-digit taking away | 2-digit taking away, flashed as a column | Decimal taking away |
| Spark (±) | 3-row columns | 3 rows (L4–6), 4 rows (L7) | 3 or 4 rows | 4 rows |
| Fire (×) | — | L5: tables then 3×1. L6: 10×10 tables and 3×1. L7: 3×1 and 2×2 | 3×1 and 2×2 | 3×1 and 2×2 |
| Ice (÷) | — | L6: 2÷1, then 2÷1/3÷1/4÷1. L7: 3÷1 and 4÷1 | 3÷1 and 4÷1 | 3÷1 and 4÷1 |

### Adaptive practice
- The game keeps a record for every fact (for example `7+5`, `6×8`): times seen, times right, average answer time.
- To pick a problem it makes 8 candidates and chooses one at random, weighted towards weak facts:
  - never seen: weight 1.2
  - otherwise: `0.25 + 3 × (misses + 1) / (tries + 2)`, plus 0.6 if the average time is slower than the super-help time
- A missed problem is put in a **retry queue** and comes back exactly two turns later.
- The same problem never appears twice in a row.

### Hints after a mistake
Shown in a yellow box: "The answer is X." plus one strategy line.

| Problem | Hint example |
|---|---|
| + crossing ten | Make a ten: 8 + 2 = 10, then 4 more makes 14. |
| 2-digit + | Tens first: 30 + 40 = 70. Then ones: 5 + 8 = 13. 70 + 13 = 83. |
| − small | Count up from 7 to 12. That's 5 steps, so 12 − 7 = 5. |
| 2-digit − | Take away the tens: 64 − 20 = 44. Then the ones: 44 − 7 = 37. |
| Column | One row at a time: 36 + 15 = 51, then 51 + 58 = 109. |
| Tables | Skip count by 7, 3 times: 7, 14, 21. |
| 3×1 | Break it apart: 900 × 4 = 3600, 50 × 4 = 200, 7 × 4 = 28. Add them up: 3828. |
| 2×2 | Break it apart: 68 × 30 = 2040 and 68 × 6 = 408. Add them up: 2448. |
| ÷ tables | Think times: 7 × ? = 56. 7 × 8 = 56, so the answer is 8. |
| ÷ | Split 3934 into 3500 + 420 + 14. Divide each part by 7: 500 + 60 + 2 = 562. |
| Decimals | Line up the decimal points and work like whole numbers: 96.30 + 2.60 = 98.90. |

*Future option:* replace these with the exact abacus words the child's school uses ("advance to 50", "friend of 10").

---

## 4. Invisible mode (the heart of the game)

| Rule | Value |
|---|---|
| Where | Switch on every level (remembered). Always on at Level 8. Turned on automatically by "All levels". |
| Columns and +/− | Each number flashes on its own, then the screen says **Total =**. A minus row shows as "−24". |
| × and ÷ | The whole problem ("957 × 4") flashes once, then the screen says **Answer =**. |
| Flash time | Starts at **1.00 s per number**. Decimals stay 1.4× longer; a whole × or ÷ problem stays 2.2× longer. Gap between numbers: the shorter of 0.22 s and a third of the flash time. |
| Speeding up | After **3 right answers in a row**, flash time × 0.88 (12% faster). Fastest: 0.25 s. |
| Slowing down | After a **miss**, flash time × 1.15 (15% slower). Slowest: 2.5 s. |
| See again | "See the numbers again" replays the flash. That answer can't be a super help and doesn't count towards speeding up. |
| Read aloud | Grown-ups can switch flashing to the device voice: "54", "52", "minus 24", "957 times 4", "84 divided by 4". |
| Mind abacus | A faint empty abacus (5 rods) sits behind each flashed number as a cue to picture the beads. |
| Timer | The super-help timer starts only after the last number has flashed. |
| Rewards | **Double XP**. Helping a critter in invisible mode earns its **ghost card**. The wild critter looks ghostly (see-through with a soft glow). |
| Display | "Flash speed: 0.88 s per number" under the problem while helping. |

---

## 5. Elements

Each element is a kind of math. The helping critter's element decides the problem type.

| Element | Symbol | Math | Colour |
|---|---|---|---|
| Leaf | + | Adding | `#1E8A3C` |
| Water | − | Taking away | `#2F6FE0` |
| Spark | ± | Mixed + and − columns | `#B26A00` |
| Fire | × | Multiplying | `#E8590C` |
| Ice | ÷ | Dividing | `#0E8FC0` |

### Helpfulness chart (helper → critter being helped)

| Helper \ Critter | Leaf | Water | Spark | Fire | Ice |
|---|---|---|---|---|---|
| Leaf | 0.5 | **2** | 1 | 1 | 1 |
| Water | **2** | 0.5 | 1 | 1 | 1 |
| Spark | 1.5 | 1.5 | 0.5 | 1.5 | 1.5 |
| Fire | 1 | 1 | 1 | 0.5 | **2** |
| Ice | 1 | 1 | 1 | **2** | 0.5 |

Kid-friendly rules shown in the game:
- **Opposites help the most:** water helps leaves grow and leaves give the pond shade; fire warms icy critters and ice cools hot ones.
- **Spark** lights the way for everyone, so it is extra helpful to every other element.
- **The same element** only helps half as much.

Teammates that are extra helpful to the current wild critter get a dashed outline.

---

## 6. Critters

Ten original critters, each based on a Canadian animal. Every critter needs the art states listed in section 10.

| Critter | Element | Animal | Signature move | Look | Where found |
|---|---|---|---|---|---|
| Sprig | Leaf | Moose calf | Leaf Toss | Stands on two hooves; big head, tan-brown body with a cream belly, long cream muzzle, two leafy branch antlers, a little leaf tail | Starter choice; Levels 1–4, 6–9 |
| Maplit | Leaf | Red fox | Maple Swirl | Four-legged fox with tall pointed ears, white cheeks and chest ruff, dark paws, and a big fluffy tail that ends in a green maple leaf | Levels 1–5, 7–9 |
| Puddle | Water | Bunny | Splash Tail | Sitting bunny with big feet; white with black and dark chocolate-brown markings (based on the family's real bunny): dark ears, a dark patch around its left eye, a dark spot beside its pink nose, a dark stripe along its back, spots on its side and tail, and a blue water-drop mark on its forehead | Starter choice; Levels 1–4, 6–9 |
| Loonie | Water | Common loon | Lake Wave | Floating bird with a long dark body, white chest, white back spots, a white neck ring, red eyes and a long grey beak; sits on a ripple | Levels 1–5, 7–9 |
| Zapchuck | Spark | Groundhog | Bolt Burrow | Chubby two-legged groundhog, cream belly, buck teeth, a tall yellow lightning crest on its head, zig-zag spark marks on its sides, a short tail with a yellow tip | Joins you on Level 4; found on 4, 6–9 |
| Voltcoon | Spark | Raccoon | Static Swipe | Two-legged raccoon with dark gloves and feet, black eye mask, spiky yellow cheek tufts, and a big ringed tail with glowing yellow bands | Levels 4–5, 7–9 |
| Embear | Fire | Bear cub | Ember Hug | Two-legged bear cub with a cream belly and muzzle, a flame tuft on its head and a little flame mark on its tummy | Joins you on Level 5; found on 6–9 |
| Torchupine | Fire | Porcupine | Spark Quills | Low four-legged porcupine with a cream face and long snout, a fan of glowing orange and yellow quills on its back and a small quill mohawk | Levels 6–9 |
| Flurrbit | Ice | Arctic hare | Snow Hop | Standing arctic hare with very long ears, big feet, a necklace of little ice crystals, a snowflake mark on its forehead | Joins you on Level 6; found on 5, 7–9 |
| Polapup | Ice | Polar bear cub | Ice Pounce | Sturdy four-legged polar cub with a crown of ice crystals and more crystals along its back | Levels 5, 7–9 |

**Starter:** the child picks Sprig (Leaf, adding) or Puddle (Water, taking away), then gives it a name. The first critter to help is always the other one, at level 1, and it always ends up joining the team.

**Naming:** kids can name any critter on their team.
- The name is asked right after picking the starter, and offered ("Give it a name") when a new friend joins.
- Any critter can be renamed from its card.
- Up to 12 letters. Symbols such as < > & and quotes are removed. Names stay on the device and are never shared.
- Choosing "Call it Puddle" keeps the species name.
- Team names appear everywhere: helping messages, team list, switcher and cards. Cards also show the species name under a nickname. Wild critters always use the species name.

Puddle and Flurrbit are both bunnies, but they look different: Puddle is a white bunny with dark brown-black ears and spots, and Flurrbit is a white snow hare with tall upright ears.

**Befriending:** after a win, a critter you don't have yet always joins, at one level below the wild critter. Exception: Spark, Fire and Ice critters only join once Level 4, 5 or 6 (respectively) is open. Before that they "wave goodbye".

**Gift critters:** the first visit to Level 4 gives Zapchuck, on Level 5 Embear, on Level 6 Flurrbit, at the team's average level. The gift critter helps first on that visit, so the child tries the new kind of math straight away.

**Ideas for expansion:**
- Evolutions at critter level 10 and 25 (for example Sprig → Antlerleaf → Great Maplemoose)
- A boss critter per level
- Shiny ghost variants as animated cards

---

## 7. Helping rules and formulas

| Thing | Formula / value |
|---|---|
| Your critter's energy | `40 + 8 × level`. Full again after every visit. |
| Wild critter's happy meter | Needs `30 + 8 × level` happy points to fill |
| Wild critter's level | Your strongest critter's level + random −2 to +1, at least 1, at most the place's maximum (L1: 3, L2: 7, L3: 11, L4: 13, L5: 15, L6: 18, L7: 22, L8: 26, L9: 28) |
| Happy points per help | `round((8 + 2 × level) × helpfulness × super)`, at least 1. Helpfulness from section 5; super help = 1.5 |
| Tiredness | `round(7 + 1.6 × wild level)` energy, only after a wrong or slow answer |
| Super help | Right answer within the problem's super-help time (table below) |
| Power bar | Shows 2.5 × super-help time. The gold part is the super-help zone (first 40%) |
| Slow answer | Right, but after the whole power bar has run out: the meter fills, then your buddy gets a little tired |
| Wrong answer | "Not quite!", the hint appears, your buddy gets a little tired |
| Switching | Tap any awake teammate at any time. It's free, and a new problem appears for its element |
| Napping | At 0 energy a critter naps. The next awake teammate takes over automatically |
| Nap time | Everyone napping. "Nap time!" screen. All XP earned is kept |
| Heading home | "Head home" returns to the map with no penalty |

### Super-help times

| Problem | Super-help time |
|---|---|
| + up to 10 / − up to 10 | 4.0 s / 4.5 s |
| + up to 20 / − up to 20 | 6.0 s / 6.5 s |
| 2-digit ± without carrying | 9 s |
| 2-digit + / − with carrying | 13 s / 14 s |
| Tables ×2, ×5, ×10 / other tables | 5 s / 6 s |
| 3-digit × 1-digit | 10 s |
| 2-digit × 2-digit | 25 s |
| 2÷1 / 3÷1 / 4÷1 | 7 s / 12 s / 18 s |
| 3-row column / 4-row column | 10 s / 14 s |
| Decimals | 10 s |

### XP and levels

| Event | XP (invisible mode ×2) |
|---|---|
| Right answer | 6 |
| Super help | 9 |
| Filling the happy meter (critter that finished helping) | 20 |
| Winning (other awake teammates) | 6 |

- **XP needed for the next level:** `20 + 10 × current level`.
- There is no level cap.

---

## 8. Progress and rewards

| Reward | Rule |
|---|---|
| Daily quest | Help 5 critters today |
| Day streak | +1 when the quest is completed on the day after the last completed quest. It resets if a day is missed |
| Level unlock | 4 critters helped on the current level |
| Critter cards | 10 cards. Silhouette until met; name shown once seen; full card when befriended |
| Ghost cards | One per critter, earned by helping it in invisible mode |
| Break reminder | On the win screen after 20 minutes of play: "Great time for a stretch and a snack!" |

---

## 9. Screens

| Screen | What's on it |
|---|---|
| **Choose your first buddy** | Two big cards: Sprig and Puddle, each with element badge, one-line description and math type |
| **Name your buddy** | Big critter art, a name box filled with the species name (selected, ready to type over), "Save name" and "Call it Puddle" |
| **Where do you want to start?** | Two choices: "Level 1" or "All levels" (opens all and turns on invisible mode) |
| **Home / map** | Header: logo, today's quest bar (x/5), streak, Critter cards, Grown-ups, Sound. The illustrated map with 9 numbered level nodes on a dotted path (locked ones show a padlock). Level panel: "Level N", place name, what you learn, element badges, unlock progress bar, **Invisible mode** switch with flash speed, **Find a wild critter** button. Your team grid (art, name, element, level, XP bar). Element guide card |
| **Helping** | Arena (16:11) with level background; wild critter top-right with info box (name, level, element, happy meter); your critter bottom-left facing right with info box (energy bar and numbers). Panel: message line, hint box, problem (in a line, or stacked in a column like the worksheets), answer box, power bar, keypad (1–9, decimal point, 0, Del, Attack), flash speed, "See the numbers again", team switcher row, Run home |
| **Win / new friend** | Big critter art, "You helped X!" or "X wants to be friends!", list of news (level ups, unlocks, ghost cards, quest done), Help another critter / Back to map |
| **Nap time** | Sleeping critter, kind message, Try again / Back to map |
| **Critter cards** | Grid of 10 cards with art or silhouette, name, element, level, ghost card tag |
| **Grown-ups** | Problems answered and % right; critters helped; the 10 most-missed facts; flash speed with Flash slower / Flash faster; flash on screen vs read aloud; open all levels; erase progress (tap twice) |

**Layout:** every screen must work from a 390 px phone to a wide laptop. The helping screen uses two columns on wide screens (arena left, panel right) and stacks on narrow ones. Touch targets are at least 44 px; keypad keys at least 56 px.

---

### 3D helping arena
The arena is a real 3D scene (three.js r128 from cdnjs). If the library can't load or the device has no WebGL, the game falls back to the flat drawn arena automatically, and everything else works the same.

| Part | How it works |
|---|---|
| Critters | All 10 are built in 3D from rounded toy-like parts (separate head, body, legs, arms, tails) with a dark outline and soft cartoon shading. They breathe, blink, and their flames, leaves, ears and crystals move. |
| Scenes | Each level has its own 3D place: maple tree and falling leaves, lake, pine forest with fireflies, storm with lightning and rain, snowy fence with snowfall, Northern Lights with stars, mountain peaks, foggy harbour with a turning lighthouse beam, and market stalls with string lights. |
| Camera | Swoops in at the start of each visit. Dragging sideways turns the view a little; it drifts back when let go. |
| Helping move | Your critter hops and sends gentle helping magic in its element (a leaf, a water drop, a spark, a warm glow, an ice crystal). It floats over and bursts into sparkles. |
| Super help | A soft golden glow, three sparkles float over, and the critter cheers with hearts. |
| Combo | 3 or more right answers in a row show a "Combo ×3!" banner. It's only a visual; points don't change. |
| Cheering up | Each help makes the wild critter glow, hop and give off hearts. |
| Worried / tired | After a wrong or slow answer the wild critter wobbles a little (worried) and your buddy droops (tired). Nobody is hit. |
| Petting | Tap your critter: it hops, squeaks and hearts float up. Tap the wild critter: it wiggles. |
| Napping | A critter out of energy closes its eyes and tips over for a nap. A new teammate pops in. |
| Happy numbers | "+12" or "Super help! +18" float above the critter being helped. |
| Invisible mode | The wild critter is see-through with a pale glow. |
| Motion settings | When the device asks for reduced motion, idle animation, particles and camera swoops are switched off. |

Other 3D touches:
- The world map tilts like a board on a table and leans toward the pointer; open level buttons gently bob.
- Critter cards flip over in 3D to show the signature move, description, math type and who it is extra helpful to.

### Explore and make friends (Pokémon Go-style mode)
Every open level has two buttons: **Help a wild critter** and **Go exploring**.

| Part | How it works |
|---|---|
| Exploring | A 3D version of the level with grass and flowers. The first critter on the team walks wherever the child taps; the camera follows from above. Tapping the buddy makes it hop with hearts. |
| Wild critters | Three wait in the world at a time, each standing on a glowing ring. They watch the buddy. Walking up to one (or tapping it) starts a friendship visit. They come from the level's critter list, only from elements already open. |
| Friendship screen | The wild critter stands in the middle. A white target ring and a coloured ring that keeps shrinking and growing sit around it. A friendship bead (an abacus bead) waits at the bottom. |
| Charging the bead | Solve one problem. It uses the wild critter's element if that kind of math is open on this level, otherwise the level's main math. Invisible mode works here too. |
| Tossing | Swipe up on the scene (or tap Toss!, or press Help!/Enter again). The bead floats gently over and hovers in front of the critter while it decides. Swiping far left or right sends the bead floating off and back, without using it. The page scrolls up to the critter when the bead is ready. |
| Friendship chance | 25% + answer speed (fast 30%, normal 18%, slow 8%) + ring timing (up to 35%, best when the coloured ring is smallest) + 12% for each earlier toss it said no to, at most 95%. "Nice!", "Great!" or "Excellent!" shows the timing. |
| Beads | 5 per visit. A wrong answer, or a toss the critter is still too shy for, uses one. With none left, the critter hops home. |
| Friends! | The critter thinks for a moment, takes the bead with a happy hop, hearts and gold stars. A new critter joins the team (and can be named); one you already have gives the whole team bonus XP. Ghost cards work as when helpiles. A catch counts as a win for the daily quest and for opening the next level. |
| Photo mode | "Use a photo" opens the camera or photo picker. On the friendship screen the critter then appears on that picture, like it's in the room. The photo stays on the device and isn't saved. A live camera feed and GPS aren't possible inside the game page, so this replaces them. |
| Without 3D | The world shows three wild critters to tap, and friendship uses the Toss button. |

## 10. Art direction and asset list

### Style
- **Look:** cute creature-collector monsters (the genre style of monster-catching games, but every design is our own). Each critter has a big head on a smaller body, real legs, arms or paws, and a tail or signature part with its own shape, so you can tell them apart by outline alone. Element features grow out of the body (leaf antlers, flame tufts, ice crowns, lightning crests). Chunky and sticker-like: Thick dark outline (`#13233A`, about 2.5% of the sprite width), soft radial shading lit from the top-left, a white shine highlight, pink blush cheeks, big glossy dark eyes with one large and one small white sparkle, an open smile with a little pink tongue. Simple shapes; readable at 48 px.
- **Palette:** sky blue background `#5EC8FF`, sun yellow `#FFD23F`, coral action colour `#FF4F6D`, ink `#13233A`, white cards; element colours from section 5. Night version: deep navy `#0C1A33`.
- **Type:** Fredoka (titles, numbers), Nunito (body).
- **Originality:** all designs must be original. In prompts, describe the animal and features; never name existing games or characters.

### Critter sprites (10 critters)

| State | Notes |
|---|---|
| Front idle | Main pose, facing the viewer at a slight angle. Used everywhere; mirrored for your own side when helping |
| Helping | Leaning forward kindly with an element effect (leaves, splash, spark, flame, snowflakes) |
| Hurt | Squinting, small recoil |
| Sleep (napping) | Eyes closed as happy arcs, "z" optional |
| Happy / befriended | Hopping with sparkles |
| Ghost variant | Same pose, see-through, pale outline glow (for ghost cards and invisible mode) |

**Format:** transparent PNG or WebP, 1024 × 1024, critter centred, feet at about 92% height with a soft oval shadow, same scale for all critters.

### Backgrounds (9 helping arenas, 16:11, about 1600 × 1100)

| Level | Arena scene |
|---|---|
| 1 Nose Hill Park | Sunny meadow, a red maple tree, rolling green hills |
| 2 Prince's Island Park | Blue lake with sparkles, sandy shore, distant blue mountains |
| 3 Fish Creek Park | Tall dark-green conifers, mist, mossy ground |
| 4 Calgary Tower | Stormy purple-blue sky, grey clouds with a lightning bolt, green shore |
| 5 Olympic Ski Hill | Flat snowy plain, wooden fence, light snowfall, pale sky |
| 6 Glenmore Reservoir | Night sky with green and pink aurora, stars, snowy ground |
| 7 Rocky Mountains | Grey mountains with snow caps, rocky ground |
| 8 Bow River Mist | Red-and-white lighthouse, fog bands, grey-blue harbour water |
| 9 Kensington Shops | Warm sunset, market stalls with striped red, blue and green awnings, wooden boardwalk |

Each arena needs two flat ground spots for critters: upper right (wild critter) and lower left (your critter).

### Other art

| Asset | Notes |
|---|---|
| World map | Wide illustrated map (about 2000 × 1120) travelling left to right then back across the top: meadow → lake → rainforest → storm → snowy prairie → aurora night (top right) → mountain peaks → harbour with lighthouse → market. Dotted path linking 9 spots; nodes are added by the game |
| Logo | "Mathlings" wordmark with Sprig peeking over it |
| Element icons | 5 round badges: leaf (+), water drop (−), lightning (±), flame (×), snowflake (÷) |
| Mind abacus | Simple outline abacus, 5 rods, one top bead and four bottom beads per rod, for showing faintly behind flashed numbers |
| UI | Padlock, star, streak flame, quest bar, card frame, ghost card frame |
| Effects | Helping sparkles, super-help glow, element helping effects (5), level-up sparkles, befriend hearts, confetti |

### Animations

| Animation | Timing |
|---|---|
| Idle | Gentle bob, 2 s loop |
| Helping hop | A small hop in place, 0.45 s |
| Cheer | Golden glow and a little bounce, 0.7 s |
| Worried / tired | A small wobble, or a droop and back, 0.6–0.7 s |
| Nap | Eyes close, tips over slightly, 0.5 s |
| Appear | Pop in from small, 0.45 s |
| Win | Hop twice |
| Happy numbers | "+12" or "Super help! +18" pop over the critter being helped |

All motion must switch off when the device asks for reduced motion.

### Ready-to-use image prompts
Use the same style block at the start of every prompt so all art matches:

> **Style block:** cute original creature-collector monster, anime-style chibi proportions with a big head, small body, stubby legs and a distinct tail, sticker style, thick dark navy outline, soft top-left lighting, white shine highlight, big glossy dark eyes with white sparkles, open happy mouth, pink blush cheeks, simple shapes, kid-friendly, clean vector look, centred on a transparent background, soft oval shadow under the feet, full body, no text

| Asset | Prompt (after the style block) |
|---|---|
| Sprig | a baby moose calf standing on two hooves, tan-brown body with cream belly, long cream muzzle with two nostrils, two small branch antlers each holding bright green leaves, droopy ears, a tiny leaf tail, happy smile |
| Maplit | a four-legged baby fox, orange body, white cheeks and fluffy white chest, tall pointy ears with dark insides, dark paws, a big fluffy curling tail with a bright green maple leaf at the tip, cheerful |
| Puddle | a baby bunny sitting up, big head and big hind feet, white fur and black and dark chocolate-brown markings: both long upright ears solid black-brown, a dark patch around its left eye, a small dark spot beside its pink nose, a dark stripe along its back, a couple of dark spots on its side, a white fluffy tail with a dark spot, a small shiny blue water-drop mark on its forehead, tiny paws on its tummy, happy smile, sitting |
| Loonie | a baby loon bird floating on a small blue ripple, long dark charcoal body with white polka dots on its back, white chest, white striped neck ring, dark green-black head, grey pointed beak, red eyes |
| Zapchuck | a chubby baby groundhog standing on two legs, golden-brown body, cream belly and muzzle, two buck teeth, a tall yellow lightning-bolt crest on top of its head, yellow zig-zag spark marks on its sides, short tail with a yellow tip |
| Voltcoon | a baby raccoon standing on two legs, light grey body with white belly, dark grey hands and feet, black eye mask, white muzzle, pointed ears, spiky yellow cheek tufts, a big curling ringed tail with glowing yellow stripes |
| Embear | an orange-brown bear cub standing on two legs, cream belly and muzzle, round ears, a warm orange and yellow flame tuft on its head, a small flame mark on its tummy, cosy and friendly |
| Torchupine | a low four-legged baby porcupine, brown body, light tan face and long snout, a big fan of glowing orange and yellow quills on its back, a little quill mohawk |
| Flurrbit | a baby arctic hare standing on big feet, white body with icy blue shading, very long ears with pale blue insides, a necklace of small blue ice crystals, a blue snowflake mark on its forehead, buck tooth, fluffy tail |
| Polapup | a sturdy four-legged polar bear cub, white body with icy blue shading, black nose, round ears, a crown of pale blue ice crystals and a few crystals along its back |
| Ghost variant | same character, semi-transparent with a pale glowing outline, floating slightly, magical and friendly, not scary |
| Arena (example) | *(no style block)* cute flat cartoon game background, Level 4 Calgary Tower: stormy purple-blue sky, rounded grey clouds with a yellow lightning bolt, rolling green shore, two flat clear ground areas (upper right and lower left) for characters, thick dark outlines, no characters, no text, 16:11 |
| World map | *(no style block)* cute illustrated game world map, flat cartoon style with thick dark outlines, a dotted path winding through: sunny meadow with red maple tree, blue lake, dark green rainforest, storm cloud with lightning, snowy prairie with fence, night sky with green and pink northern lights in the top right corner, snowy mountain peaks, foggy harbour with red-and-white lighthouse, market stalls with striped awnings, no text, 16:9 |

**Tips for consistency:**
- Generate Sprig first and use it as the reference image for every other critter.
- Keep the same seed and size, and ask for the same outline thickness each time.

---

## 11. Sound

| Moment | Sound |
|---|---|
| Key tap, bead click | Short soft click |
| Help / super help | Bright two-note "pop", higher for a super help |
| Tired / wrong | Soft two-note sigh (never harsh) |
| Win | Five-note rising chime |
| Level up, new friend | Sparkly jingle |
| Music (optional) | Light, looping, one calm track per region type; off by default during invisible flashes so the child can concentrate |

There is one Sound on/off switch in the header.

---

## 12. What the game saves

Saved in the browser on the device (no account). Developers rebuilding the game should keep these fields:

| Field | Meaning |
|---|---|
| `starter` | Chosen first buddy |
| `nick{}` | Names the child gave to team critters |
| `team[]` | Each critter: species, level, XP |
| `seen{}` | Critters met (for card silhouettes) |
| `wins[9]` | Critters helped per level |
| `unlocked` | How many levels are open |
| `inv` | Invisible mode on/off |
| `fms` | Flash time per number, in ms (default 1000) |
| `listen` | Read aloud instead of flashing |
| `ghosts{}` | Ghost cards earned |
| `facts{}` | Per fact: tries, right, average time |
| `day`, `streak`, `last` | Daily quest and streak |
| `battles`, `sel`, `muted` | Total visits, selected level, sound |

---

## 13. Roadmap

| Priority | Feature |
|---|---|
| Next | **Flash sprint:** 10–20 invisible columns in a row with a goal speed, like abacus competitions |
| Next | **More rows:** invisible columns of 5–10 numbers for advanced players |
| Next | **Sheet challenge:** a timed run of 40 or 50 problems matching a real worksheet, with the time to beat |
| Soon | Hints written in the school's abacus words, with an animated abacus showing the bead moves (link to Bead buddies) |
| Soon | Boss critter on each level; evolutions at critter level 10 and 25 |
| Soon | Eggs that hatch after 3 days of practice |
| Later | Division by 2-digit numbers, multiplication 3×2, decimal × and ÷ (if they appear on later sheets) |
| Later | Sync between devices and a parent report emailed weekly (needs accounts) |

---

## 14. Hand-off notes for Higgsfield (or any other tool)

1. **Generate art in this order:**
   - Sprig, which sets the style
   - the other 9 critters, using Sprig as the reference
   - the ghost variants
   - the 9 arenas
   - the map, logo and icons
2. **Swapping art into the prototype:** each critter is drawn by one function in `ART` in `mathlings/index.html`. Replace a function's output with an `<image href="sprig.png" width="120" height="120"/>` (or an `<img>`) and keep the same 120 × 120 box. Arenas replace the `drawArena()` output; the map replaces `mapArt()`.
3. **Keep the mechanics in section 3–8 exactly.** They are tuned so that helping one critter takes 3–5 problems and a daily quest about 10 minutes.
4. **Test on a tablet:** check that flashed numbers are big and clear, that the keypad is comfortable, and that read-aloud mode speaks clearly.
