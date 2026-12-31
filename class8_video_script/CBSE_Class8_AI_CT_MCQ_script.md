# CBSE Class 8 — Computational Thinking & AI: All MCQs
Source: "Computational Thinking and Artificial Intelligence, Class 8 Teacher Handbook" (CBSE, March 2026), uploaded as `class 8 answer.pdf`.
Answers are taken from the handbook's own answer keys and worked solutions.

## Scope and counts
| Block | Chapter | MCQs in PDF | Notes |
|---|---|---|---|
| Part 1 CT | Ch1 A Square and a Cube | 10 + 1 unnumbered | Unnumbered "shaded boxes" question sits after Q10 |
| Part 1 CT | Ch2 Power Play | 10 + 1 unnumbered | Unnumbered "Enter all letters…" question after Q10 |
| Part 1 CT | Ch3 A Story of Numbers | 10 + 1 unnumbered + 7 activity MCQs | Activity MCQs are in "Measure your Height" |
| Part 1 CT | Ch4 Quadrilaterals | 10 + 1 unnumbered | Unnumbered "Board X / Board Y" question |
| Part 1 CT | Ch5 Number Play | 10 + 1 unnumbered | Unnumbered "switchboard" question |
| Part 1 CT | Ch6 We Distribute Yet Things Multiply | 10 + 1 unnumbered | Unnumbered "coins hidden in grid" question |
| Part 1 CT | Ch7 Proportional Reasoning | 10 + 1 unnumbered | Unnumbered "blocks vertical arrangement" question |
| Part 2 AI | Ch1 AI Project Lifecycle | 5 | |
| Part 2 AI | Ch2 AI and Its Applications | 5 | |
| Part 2 AI | Ch3 Data and Fairness in AI | 0 | No MCQ section |
| Part 2 AI | Ch4 Ethics and Responsible AI | 5 (A–E) | |
| | **Total** | **99** | |

Flags:
- 📷 = the options or the question depend on a figure. The figure has to be cropped from the PDF page, or the question is skipped or narrated as text only.
- ⚠ = the PDF has a printing problem that must be fixed before recording.

## Standard scene template (per question, from master prompt)
1. Question + 4 options on screen; read in English (Indian accent).
2. 5-second countdown: "आपके पास 5 seconds हैं, सोचिए!"
3. Correct option turns green, soft "ding".
4. Hindi explanation, 30–45 seconds, with diagram/animation or real-life example.
5. "Key Point" box, one line.

---

# PART 1 — COMPUTATIONAL THINKING

## Chapter 1: A Square and a Cube

**C1-Q1** 📷 — In the grid, all circles follow the same theme. What is the value of A + B?
a) 12  b) 14  c) **13**  d) 15
- Hindi: हर circle में उसके जुड़े grey cells के digits के squares का sum लिखा है। 92 + B² = 117 से B = 6 और B² + A² = 85 से A = 7 मिलता है। तो A + B = 13।
- Key Point: Sum of squares से unknown digit निकालो।

**C1-Q2** — Sam writes natural numbers: three perfect cubes and three perfect squares, no number has more than two digits. Minimum number of distinct numbers?
a) 3  **b) 4**  c) 5  d) 6
- Hindi: 1 और 64 दोनों perfect square और perfect cube हैं। इसलिए 4 numbers काफी हैं।
- Key Point: जो number square और cube दोनों हो, वह दोबारा गिनने से बचता है।

**C1-Q3** — AB is a two-digit number whose cube is a 4-digit number "__ __ __ C" with A < C < B. How many different values can C have?
a) **2**  b) 3  c) 4  d) More than 4
- Hindi: 10 से 21 तक के cube 4-digit हैं। Units digit 7 या 8 होने पर उसका cube छोटा units digit देता है, और तब C = 2 या 3।
- Key Point: Cube का units digit सिर्फ original number के units digit पर निर्भर करता है।

**C1-Q4** — 56 × k is a perfect cube, k natural number. Smallest possible k?
a) 36  **b) 49**  c) 56  d) 72
- Hindi: 56 = 2×2×2×7। 7 को तीन बार चाहिए, इसलिए k = 7×7 = 49।
- Key Point: Perfect cube के लिए हर prime तीन या उसके गुणज बार चाहिए।

**C1-Q5** 📷 — Each geometric shape denotes an operation. What comes in place of "?"
a) 2888  b) 1914  **c) 1924**  d) 340
- Hindi: Square के अंदर 14 है, तो 14² = 196; cube के अंदर 12 है, तो 12³ = 1728। 196 + 1728 = 1924।
- Key Point: Shape से बताए गए operation को पहचानो।

**C1-Q6** — XYZ is a 3-digit number that is the square of a multiple of 5. Highest possible remainder of XYZ/100?
a) 10  b) 15  c) 20  **d) 25**
- Hindi: 15² = 225 और 25² = 625, इनका remainder 25 है। 0 में end होने वाले multiples का remainder 0 होता है।
- Key Point: Square के आखिरी दो digits पहले ध्यान से देखो।

**C1-Q7** — Pattern n³ − (n−1)³ = 1 + n(n−1)×3. Which digit appears the highest number of times in the expression for 13³ − 12³?
**a) 1**  b) 2  c) 3  d) 4
- Hindi: 13³ − 12³ = 1 + 13×12×3 है। इसमें 1 तीन बार आता है, जो सबसे ज़्यादा है।
- Key Point: Pattern पहचानो और expression लिखो।

**C1-Q8** 📷 — Fill the grid with squares and cubes of digits 2 to 5 (rules: each appears twice; square and cube of same number not in same row/column; same numbers not diagonal). Maximum possible sum of cells in Shape A?
**a) 197**  b) 161  c) 193  d) 216
- Hindi: Shape A में 8, 64 और 125 रखने से सबसे बड़ा sum 8 + 64 + 125 = 197 बनता है।
- Key Point: सबसे बड़ी value को सबसे ज़्यादा "fit" करने वाली shape में रखो।

**C1-Q9** 📷 — Logic machine: column 1 → column 4 through tunnels. Sum of A, B, C?
a) 2259  b) 1795  c) 180  **d) 1788**
- Hindi: पहली tunnel में number² − 1 = 48 (A)। दूसरी tunnel में digits का sum = 12 (B)। तीसरी tunnel में cube = 12³ = 1728 (C)। Sum = 48 + 12 + 1728 = 1788।
- Key Point: हर tunnel का rule अलग है, पहले उसे पहचानो।

**C1-Q10** 📷 — Every column follows a rule. What number replaces "?"
a) 17  **b) 18**  c) 19  d) 21
- Hindi: Rule है: Bottom = √(Top × Middle)। Column 4 में 12 × 27 = 324, √324 = 18।
- Key Point: पहले 2–3 known columns से rule निकालो, फिर test करो।

**C1-Q11** (unnumbered in PDF) 📷 — Boxes A, B, C, D labelled 1, 2, 3 with rules. In the shaded boxes, which number occurs the highest number of times?
a) 1  **b) 2**  c) 3  d) All equally
- Hindi: Column C में 3 आता है, फिर column D और sum rules से 2 और 1 की जगह तय होती है। Final arrangement में 2 तीन बार आता है।
- Key Point: Logic से एक-एक cell तय करो।
- ⚠ PDF में यह question बिना number के है और इसकी solution पेज दोहराए गए हैं।

## Chapter 2: Power Play

**C2-Q1** — Terms 64, 16, 27, 256, 25, 729 (written in exponential form). After arranging in ascending order, how many terms stay in the same position?
a) 0  b) 1  **c) 2**  d) 3
- Hindi: Original values 64, 16, 27, 256, 25, 729 हैं। Ascending order: 16, 25, 27, 64, 256, 729। Position 3 पर 27 और position 6 पर 729, यानी दो terms अपनी जगह पर हैं।
- Key Point: Exponential form को पहले value में बदलो।

**C2-Q2** — 6, 26, 126, 626, ?
a) 3125  **b) 3126**  c) 926  d) 916
- Hindi: हर term 5ⁿ + 1 है। अगला term 5⁵ + 1 = 3126।
- Key Point: Pattern = Power of 5 plus 1।

**C2-Q3** — Team of 4 from A–G: A and B not together but at least one included; C,D both or none; E,F both or none. Number of ways?
a) 2  **b) 4**  c) 3  d) 6
- Hindi: Team में A या B होगा। C-D या E-F जोड़ी आएगी। G चौथा सदस्य बनता है। कुल 4 तरीके।
- Key Point: Conditions को जोड़ियों में बांटो।

**C2-Q4** — X, Y, Z single-digit whole numbers. 4000 < (XY)^Z < 5000. Minimum possible XY?
a) 10  **b) 16**  c) 17  d) 15
- Hindi: Z = 4 पर 10⁴ बहुत बड़ा है। Z = 3 पर 16³ = 4096 range में है, इसलिए XY = 16।
- Key Point: Power बड़ा हो तो base छोटा रखो।

**C2-Q5** 📷 — Raj selects three numbers from three distinct shapes with rules (power of 3 from R1, no repeated digit among bases and exponents). Sum?
a) 1881  b) 7968  **c) 1482**  d) 1100
- Hindi: Numbers 36, 54, 27 चुने गए: 729 + 625 + 128 = 1482।
- Key Point: Rules एक-एक करके हटाओ।
- 📷 Grid image चाहिए।

**C2-Q6** — Bag capacity 24 units; Management load 4 pts 32; Maths load 2 pts 16; Physics load 1 pts 8; Fiction load 1 pts 4. Maximum points without exceeding capacity (effective limit 16)?
a) 116  **b) 120**  c) 112  d) 104
- Hindi: पहले compulsory items रखो। फिर बची जगह में सबसे अच्छे points वाले books भरो। Answer 120।
- Key Point: Points per unit load से choice करो।

**C2-Q7** — 3 owls and 5 trees: number of combinations of 1 owl and 1 tree?
a) 9  b) 10  **c) 15**  d) 16
- Hindi: हर owl के साथ 5 trees, यानी 3 × 5 = 15।
- Key Point: Combinations = पहला × दूसरा।

**C2-Q8** — Sam has ₹4000 in coins (Re.1 in powers of 10, ₹2 in powers of 5, ₹5 in powers of 2, rest ₹10). Each of the first three denominations ≥ ₹1000. Maximum number of ₹10 coins?
a) 53  **b) 47**  c) 38  d) 45
- Hindi: ₹1000 + ₹1250 + ₹1280 = ₹3530। बाकी ₹470 से 47 coins ₹10 के।
- Key Point: Constraint के लिए सबसे छोटा valid amount लो।

**C2-Q9** 📷 — What comes in place of "?" (polygon rule: black border → n^sides, red border → sides^n)
a) 243  b) 125  **c) 343**  d) 2187
- Hindi: 7-sided red polygon में 3 है, तो 7³ = 343।
- Key Point: Border का color rule बदलता है।

**C2-Q10** — Sam (4^A) and Tim (B²) maximising game. Rules: if base > exponent, exponent n → 1/n; if base < exponent, base n → 1/n. Difference of final numbers?
a) 2  b) 3  **c) 1**  d) 0
- Hindi: Sam: 4¹ → 4^(1/1) = 4। Tim: 9² → 9^(1/2) = 3। अंतर 4 − 3 = 1।
- Key Point: Exponent को 1/n करने से बड़ी value मिलती है।

**C2-Q11** (unnumbered in PDF) 📷 — Letter-digit grid: "What will come in place of ?" with vowels, H, A, 6 rules.
a) 6  b) Y  **c) E**  d) A
- Hindi: Top-left corner में केवल Y, top-right में केवल 2 लगेगा। Rules से "?" में E ही फिट होता है।
- Key Point: Elimination से जवाब निकालो।
- 📷 Grid image चाहिए।

## Chapter 3: A Story of Numbers

**Activity MCQs (from "Measure your Height")**

**C3-A1** — Height 66 inches with decimal pipes (1, 10, 100…, 9 of each). How many pipes?
a) 21  b) 7  c) 9  **d) 12**
- Hindi: 66 = 6×10 + 6×1। कुल 12 pipes।
- Key Point: Decimal में digit = उस place पर pipes की गिनती।

**C3-A2** — Binary pipes for 66 inches?
a) 63, 3  b) 32, 16, 8, 4, 2, 1, 2, 1  **c) 64, 2**  d) 32, 32, 2
- Hindi: 66 = 64 + 2 = (1000010)₂।
- Key Point: Binary में हर pipe सिर्फ एक बार।

**C3-A3** — Binary representation of 10?
**a) 1010**  b) 1111  c) 1000  d) 1100
- Hindi: 10 = 8 + 2 = (1010)₂।
- Key Point: 8, 4, 2, 1 के table से जोड़ो।

**C3-A4** — Why can't "2" be used in binary?
a) It is illegal  **b) We can write any number using 0 and 1**  c) Computers dislike it  d) It is too big
- Hindi: 2 का मतलब 2-inch pipe है, जो पहले से है। इसलिए redundant है।
- Key Point: Digits base से छोटे होने चाहिए।

**C3-A5** — 66 inches in ternary (base 3)?
a) 2011  b) 2101  **c) 2110**  d) 2210
- Hindi: 66 = 2×27 + 1×9 + 1×3 + 0×1 = (2110)₃।
- Key Point: 27, 9, 3, 1 के table से।

**C3-A6** — Largest digit in base 3?
a) 3  **b) 2**  c) 1  d) 9
- Hindi: Base 3 में digits 0, 1, 2 हैं।
- Key Point: Largest digit = base − 1।

**C3-A7** — Write 100 in base 3?
a) (3201)₃  b) (2333)₃  c) (11000)₃  **d) (10201)₃**
- Hindi: 100 = 1×81 + 0×27 + 2×9 + 0×3 + 1×1 = (10201)₃।
- Key Point: 81, 27, 9, 3, 1 के table से।

**Questions (Ch3 Questions section)**

**C3-Q1** — Missing terms in Roman numerals: VII, VI, VI, VII, V, VIII, ____, ____, III, X. Choose the pair.
a) VI, IX  b) V, VIII  **c) IV, IX**  d) IV, V
- Hindi: दो series हैं: VII, VI, V, ___, III और VI, VII, VIII, ___, X। Missing = IV और IX।
- Key Point: Alternate series अलग-अलग पहचानो।

**C3-Q2** 📷 — Odd one out (shapes with Roman numerals).
a) b) **c)** d)  (Answer c)
- Hindi: Roman number = sides − 2 हर shape में है, सिर्फ c में नहीं।
- Key Point: Pattern: Roman number और sides का रिश्ता।

**C3-Q3** 📷 — Balance tilts towards larger weight; Roman vs Hindu-Arabic. Correct option?
Answer: **b** (763 > DCCLIX = 759)
- Hindi: DCCLIX = 759, DCXXXVII = 637। सिर्फ 763 > 759 सही है।
- Key Point: पहले Roman को Arabic में बदलो।

**C3-Q4** — Abacus: from 3,72,045 move exactly one bead from pole A to pole B (fewer beads). Highest 6-digit number?
a) 3,62,046  **b) 4,72,035**  c) 4,72,046  d) 4,62,045
- Hindi: Tens pole से एक bead lakh pole पर जाता है, तो 4,72,035 बनता है।
- Key Point: सबसे ऊंचे place value को बढ़ाने की कोशिश करो।

**C3-Q5** 📷 — Egyptian numerals; what comes in place of "?" (a = sum of inputs, c = a × b)
a) 18  b) 90  c) 36  **d) 180**
- Hindi: a = 3+3 = 6, b = 10+10+10 = 30, c = 6 × 30 = 180।
- Key Point: Rule पहले inputs पर लगाओ।

**C3-Q6** 📷 — 3-digit code (Zongs + Roman numerals); determine the code.
Answer: **b**
- Hindi: Hints से 5 (Zong, सैकड़ा) और 6 (Roman, इकाई) code में हैं।
- Key Point: Clue के "numeral type" और "position" दोनों check करो।

**C3-Q7** 📷 — Code for 208 (coded symbols; base 3 values 1, 3, 9, 27, 81).
Answer: **a**
- Hindi: 208 = 81 + 81 + 27 + 9 + 9 + 1।
- Key Point: Symbols का मान 3 की powers से।

**C3-Q8** 📷 — Two 2-digit numbers on poles; move exactly one ball. Minimum difference?
a) 1  **b) 2**  c) 11  d) 13
- Hindi: 56 और 43 में एक ball move करने से difference 2 मिलता है।
- Key Point: Tens पर ज़्यादा ध्यान दो।

**C3-Q9** 📷 — Chinese numeral password (4 digits, increasing, colour alternates between screens). How many passwords?
a) 1  b) 2  **c) 3**  d) 4
- Hindi: 1-3-4-6, 1-4-6-7, 3-4-6-7।
- Key Point: Cases बनाकर एक-एक जांचो।

**C3-Q10** 📷 — Mesopotamian numerals; minimum adjacent swaps to sort.
a) 3  **b) 4**  c) 5  d) 6
- Hindi: Adjacent swaps से 4 swaps में ascending order बनता है।
- Key Point: पहले सबसे छोटे number की जगह तय करो।

**C3-Q11** (unnumbered) 📷 — Circular track: A, B, C speeds (B half of A, C twice of A). Positions of A and B when C completes one round?
Answer: **b**
- Hindi: C एक चक्कर लगाता है तो A आधा और B एक चौथाई। Option b सही है।
- Key Point: Speed का अनुपात distance का अनुपात है।

## Chapter 4: Quadrilaterals

**C4-Q1** — Trapezium, Parallelogram, Square, Kite colored Red, Yellow, Green, Blue. Red: no parallel sides; Square not Yellow; two pairs of parallel sides not Green. Which is Yellow?
a) Trapezium  **b) Parallelogram**  c) Square  d) Kite
- Hindi: Kite = Red, Trapezium = Green, Square = Blue, Parallelogram = Yellow।
- Key Point: Elimination से एक-एक रंग तय करो।

**C4-Q2** 📷 — How many quadrilaterals are there in the figure?
a) 8  b) 9  c) 10  **d) 11**
- Key Point: सभी छोटे-बड़े quadrilateral गिनो।

**C4-Q3** 📷 — Rectangles in figure (squares count as rectangles).
a) 8  b) 9  **c) 10**  d) 11
- Key Point: Squares को भी rectangle गिनो।

**C4-Q4** 📷 — Tangram: quadrilaterals made with exactly 3 colours?
a) 4  **b) 3**  c) 2  d) 1
- Key Point: Quadrilateral = 4 sides वाली बंद shape।

**C4-Q5** — Property cards for Square, Rectangle, Parallelogram families. Which family has the most properties?
**a) Square Family**  b) Rectangle Family  c) Parallelogram Family  d) Both a and c
- Hindi: Square = 5, Rectangle = 4, Parallelogram = 2 properties।
- Key Point: Square में सब properties मिलती हैं।

**C4-Q6** 📷 — Grid of letters (S, R, K, T, P). Count adjacent pairs where diagonals bisect each other.
a) 3  b) 4  **c) 5**  d) 6
- Key Point: Diagonals bisect: Square, Rhombus, Parallelogram।

**C4-Q7** — Which option does NOT belong to the set (all 90°)?
a) Angle in semicircle  b) Half of sum of opposite angles of cyclic quadrilateral  **c) Each angle of an equilateral triangle**  d) Angle opposite hypotenuse
- Hindi: Equilateral triangle का angle 60° होता है।
- Key Point: सारे options का मान 90° जांचो।

**C4-Q8** — Which shape will NOT form a quadrilateral when two identical shapes are joined along one side?
a) Triangle  b) Rhombus  c) Trapezium  **d) Pentagon**
- Key Point: Pentagon जोड़ने पर quadrilateral नहीं बनता।

**C4-Q9** 📷 — Sheets A (rectangle) and B (right-angled triangle) overlap at red points. How many quadrilaterals?
a) 3  b) 4  **c) 5**  d) 6
- Key Point: Final figure में सभी quadrilateral गिनो।

**C4-Q10** — Paul and Sam walk on parallel paths and turn; what is certain about the shape formed?
a) Rectangle  b) No line of symmetry  **c) Opposite sides equal**  d) Both a and c
- Hindi: Shape का पक्का गुण: opposite sides बराबर।
- Key Point: Certain बात को पहचानो।

**C4-Q11** (unnumbered) 📷 — Minimum clicks to turn Board Y into mirror image of Board X?
a) 2  b) 3  c) 5  **d) 4**
- Key Point: Mirror image पहले बनाओ, फिर अंतर गिनो।

## Chapter 5: Number Play

**C5-Q1** — A, B, C, D, E: distinct whole numbers, smallest 16, consecutive difference 8. Which is definitely divisible by 32?
a) A  **b) B**  c) C  d) E
- Hindi: 16, 24, 32, 40, 48 में B = 32।
- Key Point: Arithmetic sequence पहचानो।

**C5-Q2** — Three bulbs with divisors (>3). Bulb C: divisor 7; B: 4; A: 6. For 56, which bulbs glow?
a) A and C  b) Only B  **c) B and C**  d) A and B
- Hindi: 56 ÷ 4 और 56 ÷ 7 पूरे हैं, 56 ÷ 6 नहीं।
- Key Point: Common divisor = bulb का rule।

**C5-Q3** — Digits 1, 2, 3, 5, 7, 8, 9: largest 6-digit number divisible by 9; which place values have digits pointing to a greater digit?
a) Hundreds and Ones  b) Ones and Tens  c) Thousands and Tens  **d) Ones and Thousands**
- Hindi: 8 हटाने से sum 27। Number 975321; 5 (thousands) और 1 (ones) सही।
- Key Point: Divisibility by 9 = digit sum।

**C5-Q4** — Two different two-digit multiples of 9, neither a multiple of 18. Least sum?
a) 45  **b) 72**  c) 63  d) 54
- Hindi: 27 + 45 = 72।
- Key Point: Multiple of 18 को हटाओ।

**C5-Q5** 📷 — Box 1 (multiple of 4), Box 2 (multiple of 6), both in both. Ratio of black circles in Box 1 to white circles in Box 2?
a) 2:1  b) 3:2  **c) 5:2**  d) 5:3
- Key Point: Set को दोनों boxes में बांटो।

**C5-Q6** — Ashish and Devika pick two different numbers from 2–24; product ÷ 25; Ashish wins if remainder > 14. Minimum sum?
a) 7  **b) 8**  c) 9  d) 6
- Hindi: 5 × 8 = 40 (remainder 15) या 3 × 5 = 15 (remainder 15)। Minimum sum = 3 + 5 = 8।
- Key Point: Remainder पहले, फिर product।

**C5-Q7** — Die with faces 2, 4, 6, 8, 10, 12. Which pair is on opposite faces?
a) 8 and 10  b) 12 and 6  **c) 2 and 12**  d) Cannot be determined
- Key Point: Multiples of 4 एक corner पर; opposite pairs = 2–12, 6–8, 10–4।

**C5-Q8** — Simran: 2020 age multiple of 6; 2024 age multiple of 11. Possible age in 2024?
a) 11  **b) 22**  c) 33  d) 44
- Hindi: 22 − 4 = 18 (6 का गुणज)।
- Key Point: 4 साल पीछे जाकर check करो।

**C5-Q9** — Five consecutive even numbers, middle 5p. Exactly two divisible by 4, one by 5. Possible p?
**a) 2**  b) 3  c) 4  d) 5
- Hindi: p = 2 पर sequence 6, 8, 10, 12, 14 है।
- Key Point: Option को test करो।

**C5-Q10** — Cryptarithm: MN × 6 = PQN. Smallest possible P + M?
**a) 3**  b) 1  c) 4  d) 5
- Hindi: 26 × 6 = 156 से P = 1, M = 2, sum = 3।
- Key Point: Units digit से शुरू करो।

**C5-Q11** (unnumbered) 📷 — Switchboard: 9 switches, 3 lights, every two lights have exactly two fans between them; right end not light, left end not fan. Definitely a light switch?
a) 2nd from left  b) 3rd from left  **c) 6th from right**  d) 5th from left
- Key Point: Cases बनाकर elimination करो।

## Chapter 6: We Distribute Yet Things Multiply

**C6-Q1** 📷 — Pattern 1, 2, 6, 24 → next figure (answer **a**, 120 = 24 × 5).
- Key Point: हर नया number पिछले को अगले natural number से गुणा करता है।

**C6-Q2** — Weighing scale: a² + b² = (a + b)². Which conclusion is correct?
**a) The scale can balance only when one number is 0**  b) Any values  c) Only a = b = 1  d) Single-digit natural numbers
- Hindi: 2ab = 0, इसलिए a या b में से एक 0 होना चाहिए।
- Key Point: Expansion से 2ab = 0।

**C6-Q3** — Sets numbered 1–49; set k has k marbles, price per marble 50 − k. Difference between max and min total?
a) 492 − 252  **b) 252 − 72**  c) 492 − 72  d) 502 − 252
- Hindi: Max = 625 (k=25), min = 49। Difference = 576 = 25² − 7²।
- Key Point: Product का maximum closest factors पर।
- ⚠ PDF answer option b (252 − 72) से 576 = 25² − 7² मेल खाता है।

**C6-Q4** — Merchant has (19² − 1) coins; children = distinct prime factors of 30 (3). Expression for coins left?
a) (19²−1) − 3(6×4)  **b) (19²−1) − 3(6×4 + 3×6)**  c) …  d) …
- Hindi: 360 − 72 = 288 > 180 (half), इसलिए दूसरी बार भी 3 packs। Expression b है।
- Key Point: Condition check करो।
- ⚠ Solution में "3×(6×4) + (3×6)" लिखा है, पर correct form 3×(6×4 + 3×6) है। Recording से पहले verify करें।

**C6-Q5** — Two-digit XY (different digits); add digits to number; result divisible by 3. Definitely true?
a) X multiple of 3  b) Y multiple of 3  **c) X + Y multiple of 3**  d) None
- Key Point: 11X + 2Y = 9X + 2(X+Y)।

**C6-Q6** — A, B, C distinct digits 1–9; A + B×C = 25. How many digits CANNOT be A?
a) 3  b) 4  **c) 5**  d) 6
- Key Point: A ≠ 2, 3, 5, 6, 8।

**C6-Q7** 📷 — Grid split by red line; expression for the total squares (answer **d**: (6×2) + (6×3)).
- Key Point: Left part और right part की rows × columns जोड़ो।

**C6-Q8** — Three painters: A (weekdays only, 36 days), B (off every 5th day, 40 days), C (50 days), 3 rooms/day. Expression for total rooms?
a) 3×50  b) 3×(3×50)  **c) 3×(36+40+50)**  d) 3×3×(36+40+50)
- Key Point: हर painter के working days अलग-अलग निकालो।

**C6-Q9** 📷 — Train A→B→C→D tickets: A→B ₹1, B→C ₹2, C→D ₹1. Total cost expression (answer **a**).
- Key Point: हर segment पर उस segment में सफर करने वाले passengers गिनो।

**C6-Q10** — 2(pq + rs) coded as PQ_2_RS. Simplify (a+b)(c+d) − (a−b)(c−d) = 2(ad + bc). Code?
a) AC_2_BD  b) AD_3_BC  c) AB_2_CD  **d) AD_2_BC**
- Key Point: Algebra simplify करके code rule लागू करो।

**C6-Q11** (unnumbered) 📷 — Two coins hidden in grid; which block CANNOT have a coin? Answer **c**.
- Key Point: Statements से elimination।

## Chapter 7: Proportional Reasoning

**C7-Q1** — Fruit basket: bananas = ⅓ cherries = 2 × apples; strawberries = apples + 4; each count an even number < 15. "For every 3 strawberries there are proportionately 6 ____." Answer?
a) Bananas  b) Apples  **c) Cherries**  d) All of the above
- Hindi: Basket में 4 bananas, 2 apples, 12 cherries, 6 strawberries। 3 strawberries के लिए 6 cherries।
- Key Point: Ratio से scale करो।

**C7-Q2** — A : B and C : D proportional, all different single digits; A = C − 2; D = 3B. Highest difference?
a) 2  b) 3  c) 4  **d) 5**
- Hindi: A=1, B=2, C=3, D=6; 6 − 1 = 5।
- Key Point: Equations से unknown निकालो।

**C7-Q3** — Milk and water; 15 L water added → total 120 L, milk and water as equal as possible. Then 35 L of original mixture added. Final milk : water?
a) 1:1  b) 5:6  c) 15:16  **d) 16:15**
- Hindi: Initial milk 60, water 45 (4:3)। Final milk 80, water 75 = 16:15।
- Key Point: Mixture के ratio से हिस्सा निकालो।

**C7-Q4** 📷 — Six friends in a row (ratio A:C = 1:2, E at extreme end, F at odd position, B next to D, D:E = C:B). Position of F?
a) 1  b) 3  **c) 5**  d) Cannot be determined
- Key Point: Cases बनाकर proportion से जांचो।

**C7-Q5** 📷 — Blue stars : red stars = 1 : 2; which option is proportional? Answer **c** (5 : 10 = 1 : 2).
- Key Point: Ratio को simplify करके मिलाओ।

**C7-Q6** 📷 — Ratio of completely unshaded to partially shaded rectangles. Answer **c** (5 : 7).
- Key Point: Rectangles गिनते समय squares भी गिनो।

**C7-Q7** — Ages in ratio 2:3:4, pocket money = age − ₹5, total ₹30. Minimum extra money so final amounts are in the age ratio?
a) ₹4  **b) ₹6**  c) ₹8  d) ₹12
- Hindi: Ages 10, 15, 20; आज का पैसा 5, 10, 15; g = 4 पर 8, 12, 16; extra = 3 + 2 + 1 = ₹6।
- Key Point: Whole number constraint के लिए g = 4।

**C7-Q8** — 12-hour digital clock HH:MM in ratio 1 : y (y single digit). How many times?
a) 49  **b) 89**  c) 81  d) 101
- Hindi: हर hour के लिए y ≤ 59/HH; कुल 89।
- Key Point: Constraint (MM ≤ 59) से गिनती।

**C7-Q9** — Fruit seller, 10 customers, apple:mango price 3:5 per dozen; packs ratio 1:3, multiples of 4; price whole number > 10; total ₹8064. Maximum packs one customer?
a) 24  b) 18  c) 21  **d) 19**
- Hindi: Smallest pack ₹288; 8064 ÷ 288 = 28 packs; 28 − 9 = 19।
- Key Point: दूसरे 9 customers को सबसे छोटा pack।

**C7-Q10** 📷 — Number-line fraction blocks (4/16 = 1/4 → 1 shaded, 4 white). Answer **d**.
- Key Point: Fraction simplify करो।

**C7-Q11** (unnumbered) 📷 — Blocks arrangement (circle, triangle, rectangle, star); number of arrangements. Answer **c** (2).
- Key Point: Conditions से positions तय करो।

---

# PART 2 — ARTIFICIAL INTELLIGENCE

## Chapter 1: AI Project Lifecycle

**AI1-Q1** — AI learns from:
a) Magic  b) Luck  **c) Data**  d) Guessing
- Hindi: AI data से patterns सीखता है।
- Key Point: AI का सीखना data से होता है।

**AI1-Q2** — In spam detection, the AI problem is to:
a) Send emails  b) Write emails  c) Delete all emails  **d) Identify spam emails**
- Key Point: Problem = spam पहचानना।

**AI1-Q3** — The first stage of a project cycle is:
**a) Defining the problem**  b) Data collection  c) Model development  d) Model deployment
- Key Point: पहला कदम problem को define करना है।

**AI1-Q4** — If AI predicts 8 out of 10 spam emails correctly, accuracy is:
a) 50%  b) 20%  **c) 80%**  d) 100%
- Key Point: Accuracy = correct ÷ total × 100।
- ⚠ PDF में दो options "b" लेबल के साथ छपे हैं (b) 20% और b) 80%)। Recording से पहले option "d) 100%" सुधारें; उत्तर 80% ही है।

**AI1-Q5** — AI model improves because:
a) It thinks like a human  b) It has feelings  **c) It gets new data added**  d) It gets angry
- Key Point: ज़्यादा data से model बेहतर होता है।

## Chapter 2: AI and Its Applications

**AI2-Q1** — AI helps in environmental protection by:
a) Tracking wildlife  b) Predicting pollution  c) Detecting plastic waste  **d) All of the above**
- Key Point: AI environment के कई काम कर सकता है।

**AI2-Q2** — No-code AI tools allow users to:
a) Program AI with coding  **b) Train AI models without coding**  c) Only analyse text  d) Replace teachers
- Key Point: No-code = बिना coding के model train।

**AI2-Q3** — AI can predict future health risks by analysing a patient's:
a) Favourite movies  **b) Medical history and lifestyle habits**  c) Social media posts  d) Travel destinations
- Key Point: Health risk = medical history और lifestyle।

**AI2-Q4** — Which environmental problem can AI help solve by analysing satellite images of rivers and oceans?
a) Soil degradation  **b) Plastic pollution**  c) Air pollution  d) Water shortage
- Key Point: Satellite से ocean का plastic पहचानना।

**AI2-Q5** — An example of AI in smart homes is:
a) Self-driving cars  **b) Voice-controlled appliances**  c) Tracking wildlife  d) Predicting diseases
- Key Point: Smart home = voice से appliances चलाना।

## Chapter 3: Data and Fairness in AI
No MCQ section in the PDF. Skip (no MCQs).

## Chapter 4: Ethics and Responsible AI

**AI4-Q-A** — AI ethics focuses on:
a) Making machines faster  b) Making machines cheaper  **c) Ensuring responsible use**  d) Deleting apps
- Key Point: AI ethics = जिम्मेदारी से उपयोग।

**AI4-Q-B** — Privacy means:
a) Sharing everything online  **b) Protecting personal information**  c) Hiding from society  d) Deleting apps
- Key Point: Privacy = निजी जानकारी की सुरक्षा।

**AI4-Q-C** — AI bias can occur when:
a) AI systems are turned off  **b) Data used for training is incomplete or unfair**  c) Computers are slow  d) The internet is not working
- Key Point: Biased data से biased AI।

**AI4-Q-D** — Before sharing information online, what should you do?
a) Share quickly  **b) Think about why the information is needed**  c) Forward to everyone  d) Ignore the message
- Key Point: Share करने से पहले सोचो।

**AI4-Q-E** — AI systems learn patterns from:
a) Books  **b) Data**  c) Games  d) Images
- Key Point: AI का आधार data है।

---

## Summary for approval
- Total MCQs: **99** (84 Part 1 incl. activity and unnumbered, 15 Part 2).
- Recommended format: about **20 videos**, one per chapter (5–11 questions each), 5–6 minutes each. Full run would be about 1.5–2 hours of video.
- Items needing a figure crop from the PDF: every item marked 📷 (many of the 99; count to be confirmed in the file).
- PDF printing issues to fix before recording: AI1-Q4 (duplicate "b" label), C6-Q4 (expression printed as "3 × (6×4) + (3×6)", the correct form is 3 × (6×4 + 3×6)), and the unnumbered questions C1-Q11, C2-Q11, C3-Q11, C4-Q11, C5-Q11, C6-Q11, C7-Q11 (numbering needs confirmation).
