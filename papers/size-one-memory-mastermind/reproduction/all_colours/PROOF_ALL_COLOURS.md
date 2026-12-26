# Four-peg black-peg Mastermind: remembering the last question and its answer suffices

Supplement to the paper (English translation of the full proof, 25 November 2026)

## 1. Theorem and earlier results

A secret is a word of length 4 over the colours `{0,…,c−1}`; colours may repeat. An answer gives only the number of positions where the question and the secret have the same colour. The final question, which submits the secret, is counted. After the first question is fixed, the next question is chosen **only from the last question and its score**. The remaining candidate set and the move number are used to *construct* the strategy; they are not part of the state the player carries. The size of the fixed strategy table written in advance is not bounded.

**Theorem.** Let b(4,c) be the optimal worst-case number of questions with unbounded memory and b₁(4,c) the optimal worst case under the rule above. For every integer c ≥ 2 the two values are equal, with common value

| colours c | 2 | 3 | 4 | c ≥ 5 |
|---|---:|---:|---:|---:|
| b₁(4,c) = b(4,c) | 5 | 5 | 6 | c+3 |

Including the degenerate one-colour board the value is 1. For example, with 100 colours a one-line memory needs 103 questions in the worst case, and keeping the whole history cannot do better.

Jäger and Peczarski (2011), Theorem 8(d,h), give the unbounded-memory lower bound c+3 and equality for c ≥ 5. The proofs of Proposition 1 and Theorem 2 of Jäger and Peczarski (2015) provide **strategies that ask only currently possible secrets** (candidate strategies below) and the c+2 construction for three pegs. Section 6 of that paper also contains the equality for four pegs and two colours and the unbounded values for three and four colours. The new direction needed here is the **upper bound with memory of the last pair for four pegs**. For three and four colours the companion strategy tables, replayed on 81 and 256 secrets, give the upper bounds 5 and 6. Below we prove the case c ≥ 5. [2011 paper](https://doi.org/10.1016/j.ipl.2011.06.009) · [2015 paper](https://doi.org/10.1016/j.tcs.2015.06.039)

## 2. Rules for assembling partial strategies

If a score a < 4 can actually occur for a question q, an instruction leaving (q,a) is needed. When the same (q,a) is used in several places, the uses can be merged **if the next questions are all the same**. A score of 4 ends the game at once, so it needs no next instruction. Below, a *free* question is one with no non-terminal instruction. A candidate-only tree (one that asks only possible secrets) has compatible reachable non-terminal transitions by itself: a wrong question drops out of the candidates of its descendants, and the candidates of two diverging children are disjoint.

Two closing procedures are used. With L candidates, submitting the possible candidates one by one ends within L questions. If only two coordinates vary and their colour sets form a full rectangle, with smaller side s and larger side r, the game ends within r questions when s < r and within r+1 when s = r. List the colours of each axis in order, y₀,…,y_{s−1} on the smaller axis and x₀,…,x_{r−1} on the larger, and ask the diagonals (y₀,x₀), (y₁,x₁), …. If both colours are wrong, go to the next diagonal. If exactly one is right, change only the colour of the larger axis and ask (yᵢ,xᵢ₊₁); this question is still a possible candidate, and its score tells which colour was right. If xᵢ was right, the line with xᵢ remains and at most s−i−1 candidates are submitted; if yᵢ was right, the line with yᵢ remains and at most r−i−2 candidates are submitted. Adding the i+2 questions already used gives s+1 and r respectively. On the last diagonal of a square the one remaining candidate is submitted. If one axis has a single element, the line can be scanned directly.

## 3. The first two questions

The first question is 0000. Score 4 ends the game; score 0 goes to Section 7. On score 1 ask 1000, on score 2 ask 0100. Below, (a,b) are the first two scores; positions are numbered from 1.

| Branch | Remaining candidates and strategy |
|---|---|
| (1,0) | Position 1 is 0 and the other three positions are positive. Insert the three-peg candidate strategy on the c−1 positive colours (Jäger–Peczarski 2015, §5, proof of Theorem 2 for p = 3: a P-strategy that asks (i,i,i) for i = 0, 1, … while every answer is 0, and afterwards only candidates). In four-peg coordinates its questions are (0,i,i,i) and candidates (0,x,y,z); all contain 0, so none is a diagonal probe Qⱼ. With the 2 questions used and at most (c−1)+2 more, the total is c+3. |
| (1,1) | Position 1 is at least 2 and exactly one of the last three positions is 0. Use the diagonal questions of Section 4. |
| (1,2) | Position 1 is 1 and exactly one of the last three positions is 0. Use the (1,2) sequence in the table below. |
| (2,1) | Position 2 is 0 and exactly one of the other three positions is 0. Insert the subtree of the three-peg c-colour strategy in which the first question 000 has already scored 1. The remaining three-peg budget is c+1. Each three-peg question is transferred by inserting 0 at position 2 and adding 1 to the score. The original authors' strategy (same reference, §5) starts with 000 and afterwards asks only candidates. |
| (2,2) | Position 2 is at least 2 and exactly one of the other three positions is positive. Use the (2,2) sequence in the table below. |
| (2,3) | Position 2 is 1 and exactly one of the other three positions is positive. Use the (2,3) sequence in the table below. |

The following is the complete list of the three local policies. A path is the sequence of scores **after the first two scores**; ε is the start of the branch. Score 4 always ends the game. Where the fixed questions and the grids of the table end, the remaining candidates are submitted in lexicographic order, skipping candidates that contradict an earlier wrong answer. Grids use Section 2. On path 0 of (1,2), if the two axes have equal length, they are separated by changing the colour of position 4. All axes and lists are in increasing colour order.

| Branch | path → fixed question | paths closed by a grid |
|---|---|---|
| (1,2) | ε→0010, 1→1021, 12→1120, 13→1022, 2→0001 | 0, 11, 121 |
| (2,2) | ε→0201, 1→0310, 12→1300, 13→0320, 2→0210, 3→0202 | 11, 121, 21 |
| (2,3) | ε→0200, 2→1201, 21→1210 | none |

All three policies end within c+1 questions after entry. For instance, in (2,3), score 0 on 1201 leaves the c−1 candidates in which only position 3 varies, submitted after 4 questions; score 1 on 1201 picks the positive position with 1210 and submits at most c−2 candidates after 5 questions. The general leaf sizes and all grid conditions are decided by the same finite count of Section 5.

A first answer of **3** means a unit word eᵢ(x): only position i carries a colour x > 0. Write Aₓ = (x,0,x,x). If A₁ scores 0, position 2 is determined and e₂(1),…,e₂(c−1) are asked in turn. Otherwise ask Aₓ for x = 1,…,c−2 in order: score 2 gives the colour x, and score 1 to the end gives colour c−1. Positions 1, 3, 4 are then submitted in this order, in at most 1+(c−2)+3 = c+2 questions in all. In particular e₄(x) appears in this branch only as the last submission.

## 4. The diagonal questions of (1,1) and the correct last probe

Ask Qⱼ = (j+1,j,j,j) for j = 1,…,c−2 in order while the score is 0. If all earlier Q scored 0, position 1 is at least j+1, and the last three positions hold the original 0 and two colours at least j. Hence the last Q cannot score 0. After the first Qⱼ with positive score, **m+1 questions** remain, where m = c−j (0000, 1000 and Q₁,…,Qⱼ have used j+2 of the c+3). Write the original 0 as Z and each positive v ≥ j as v−j. Then position 1 lies in 1,…,m−1 and the last three positions contain one Z. In these coordinates Q is 1000. Below, 0 denotes the transferred colour j.

- **Score 3.** The candidates are (1,Z,0,0), (1,0,Z,0), (1,0,0,Z). Submitting them in this order takes at most 3 questions.
- **m = 2.** On score 1 submit the three candidates. On score 2 put J = c−2 in the original coordinates and ask **0J00**. The candidates are the six words (J+1, permutation of (0,J,J+1)). If position 2 is 0, J+1 or J, the score is 0, 1 or 2 respectively, and two candidates remain in each case. Submit one; if needed, submit the other. The direction of this probe is needed for the induction of Section 7.
- **Score 2, m ≥ 3.** In the transferred coordinates: ε→2Z00, 2→1Z01, 1→11Z0, 11→120Z, 0→10Z1. On other paths submit the remaining list. The computation of Section 5 shows that the game ends within m+1 questions.
- **Score 1, m = 3, 4.** Use the candidate trees in the companion file small.json. Exactly 24 and 63 candidates are submitted within 4 and 5 questions respectively.
- **Score 1, m ≥ 5.** Use the questions of the companion file plan.json. Each path carries one of: a fixed question, a list, or a grid. In a list, (1,Z,1,1), if present, is kept to the end; the order of a list does not change its length, so this choice costs nothing. Every internal question is a candidate, and this word is never used as a non-terminal question. Section 5 proves the budget m+1 and this reservation condition.

## 5. A finite count that covers every number of colours

This section and the companion JSON files are the machine-checkable part of the proof. **The integer t is never tried value by value.** In Section 3 put c = 5+t and mark the colours 0,…,4 individually; all larger colours are written H. Score 2 in Section 4 uses m = 3+t and 0, 1, 2; score 1 uses m = 5+t and 0,…,4; Z is kept separate. Each H position can be chosen independently among t colours. Since colours may repeat, a word with k occurrences of H represents exactly tᵏ secrets. The fixed questions contain no H, and black pegs compare equal positions only, so the answer is constant on each such word. This also holds in the empty case t = 0. H is replaced by actual colours only inside list and grid leaves, and the two closing procedures of Section 2 depend only on the length of the list and of the two axes, so whether two H positions carry the same colour never matters.

The checker generates all possible shapes from the definitions, stops at score 4 and partitions the remaining actual answers without omission. If a list has size a+bt, it checks that a is at most the remaining budget at t = 0 and that b ≤ 1; all coefficients of t² and higher must be 0. For a grid it checks that the candidates equal the product of the colour sets of the two positions. The two axes have lengths a+bt and d+et with b, e ∈ {0,1}. The bound of Section 2 is compared with the base budget plus t, and the integer t at which the two axes become equal is checked separately. If an axis containing H becomes empty or a single element at t = 0, that branch disappears or reduces to a line.

| Local policy | fixed candidates/probes | list leaves | grid leaves | budget after entry |
|---|---:|---:|---:|---:|
| (1,2) | 5 | 6 | 3 | c+1 |
| (2,2) | 6 | 7 | 3 | c+1 |
| (2,3) | 3 | 4 | 0 | c+1 |
| Q scores 2, m ≥ 3 | 5 | 11 | 0 | m+1 |
| Q scores 1, m ≥ 5 | 27 | 38 | 9 | m+1 |

The number of candidates in the last row is 3(m−1)² + 6(m−2)(m−1) = 3(m−1)(3m−5): if position 1 is 1, none of the last positions may hold the transferred 0; if position 1 is larger than 1, exactly one must. The checker tests the polynomial 120+66t+9t² obtained with m = 5+t. Among the 27 questions, paths 003, 013, 023, 213 use 30Z3, 12Z3, 123Z, 3Z03 respectively. The candidate (1,Z,1,1) is avoided at every fixed point and grid, and as the last element of a list it needs no non-terminal key. The three finite inputs of the code are the five-colour seed (with its axes), the trees for m = 3, 4, and the path-by-path sequences for m ≥ 5. Section 8 gives the commands that check each input.

## 6. Compatibility of all policies with positive first answer

Candidate strategies on different secret sets also have different question names. (1,0), (1,2), (1,1) split the candidates with exactly one 0 according to the value of position 1: 0, 1, ≥ 2. (2,1), (2,3), (2,2) split the candidates with two 0s according to position 2: 0, 1, ≥ 2. Inside (1,1), the first positive j and the actual score define disjoint candidate sets. The names that need extra checking are therefore the **questions inserted outside the candidates** and the second questions at the start. The following are all of their intersections.

| Question | Why it overlaps, and the next instruction |
|---|---|
| 1000, 0010 | In the score-3 branch, when e₁(1) or e₃(1) misses, only score 2 is possible. In the other branches (1000,2)→0010 and (0010,2)→0001, so the instructions agree. |
| 0100, 0200, 0J00 | A wrong submission in the sequence e₂(x) scores 3. (0100,3)→0200 agrees with the entry of (2,3). The forced probe of 0200 uses only score 2; the last probe 0J00 uses only scores 0, 1, 2. Since J ≥ 3 the two probes differ. |
| 0001 | e₄(1) in the score-3 branch is a last submission. Path 2 of (1,2) uses this name freely as a non-terminal instruction. |
| 1201, 1210 | The probes of (2,3) use scores 0, 1, 2 and 0, 1 respectively. As a candidate of (1,2), 1201 lies, after the first diagonal of the square on path 0 and the change of the fourth colour, on the line where position 4 is fixed to 1; 1210 lies on the line (1,y,1,0) of path 20 (a list leaf). A wrong submission of these names on these lines scores 3 only. |
| Aₓ = (x,0,x,x) | x = 1 is the unique candidate in (1,2) that scores 2 on 0010 and 2 on 0001, so it is a last submission. For 2 ≤ x ≤ c−2, the first positive Q in (1,1) is j = x−1 with score 1, i.e. (1,Z,1,1) in transferred coordinates. The finite base and the general sequences of Sections 4–5 never use this word as a non-terminal question. |
| Qⱼ | All four positions are positive. In the other positive-answer branches every non-terminal question contains the original 0. Coexistence with first answer 0 is shown in Section 7. |

In particular the two borders containing the new colour 0 can be kept free as follows.

1. Among the words **000x**, only 0000 and 0001 are non-terminal. In the score-3 branch every e₄(x) is last, and the other candidate strategies contain only one or two 0s. The table above contains all exceptional probes.
2. **(j+1,j,j,0)** is the last submission among the three candidates when Qⱼ scores 3. **(1,c−1,c−1,0)** is the end corner of the grid (1,y,z,0), 1 ≤ y ≤ c−1, 3 ≤ z ≤ c−1, on path 11 of (1,2). For this secret, when all earlier diagonals fail and the last diagonal z = c−1 is reached, the y-question is c−3 and the separating question after it is c−2. The corner is the last submission of the remaining line. Neither kind is an exceptional probe of another branch.

## 7. Induction adding one colour

**Base.** For c = 5, seed5.json is an explicit table (not an instance of Sections 3–5) with worst case 8. Collect the set of non-terminal questions over the actual paths of all 625 secrets. Below, the five rows are three-position prefixes and the five columns are colours of the last position, numbered 0,…,4 in the order given.

- Rows: (0,3,0), (2,0,1), (4,2,4), (1,1,2), (3,4,3).
- Columns: 1, 0, 2, 3, 4.

In every coordinate, the rows (respectively the columns) use every colour exactly once. Inside the initial 5×5 block, among the cells with row number r and column number s satisfying r+s = t−1, the column numbers of the non-terminal cells for t = 5,…,9 are **3, 2, 3, 4, 4**, one each. For t = 5 the newest-column cell of that anti-diagonal is free. verify.py recomputes these values from the strategy table alone.

**Step.** Build the (n+1)-colour policy from the n-colour policy. Rows and columns are numbered 0,…,n−1. Take the n cells with r+s = n−1. By the schedule shown below at most one of them is forbidden, and the cell in the newest column s = n−1 is free. Discard the forbidden cell; if all are free, discard one cell outside the newest column. The remaining n−1 words have pairwise different values in every coordinate. Send the word of the newest column to Q₁ and the others to Q₂,…,Qₙ₋₁, one each. Filling the one missing correspondence in each coordinate gives four bijections from the old n colours to the new positive colours 1,…,n. The image of the three positions of the missing row is (1,n,n), and the image of the missing column is n.

If the new first question 0000 scores 0, all four positions are positive. Transfer the old strategy's first question and all its transitions by the four bijections. Equality and inequality in each coordinate are preserved, so every game of the old table becomes exactly one question longer and ends within n+4 questions. In the constructed policies for c ≥ 6, the only positive non-terminal questions of the policies with positive first answer, the Qⱼ, are **images of words that were free in the old policy**; hence no old instruction conflicts with them. Every other question contains 0 and differs from the transplanted positive words.

**Why the schedule continues.** Replace the old rows and columns by their images under the four bijections, keeping their numbers, and give the new row 000 and the new column colour 0 the birth number n. In the interior, where old rows meet old columns, only the cells chosen on this diagonal become newly occupied; their number sum is n−1, so they are never requested again. In the new row only 0000 and 0001 of Section 6, i.e. (n,n) and (n,n−1), are occupied. Since the old newest column was sent to Q₁, its colour is 1. The cells where the new column meets old rows are (j+1,j,j,0) of Section 6 or (1,n,n,0) of the missing row, so all are free.

Step n reads only the cells with number sum n−1, so a cell with number sum σ is requested only at step σ+1. After each step the rows are the images of the earlier rows and the new row 000, the columns are the images of the earlier columns and the new colour 0, and the occupied cells are the seed cells, the cells chosen on earlier anti-diagonals and the birth cells (h,h), (h,h−1). The two cells occupied at birth have number sums 2n and 2n−1, so they are requested for the first and only time at **steps 2n+1 and 2n** respectively, and no other birth number can occupy the same step. Since n ≥ 5 these first requests start at step 10, while the last request of a seed cell is at step 9. At step 5 the newest-column cell of the requested anti-diagonal is free. At steps 5–9, any occupied cells on the requested anti-diagonal belong to the seed block (columns 3, 2, 3, 4, 4 above). From step 10 onward, an occupied cell on the requested anti-diagonal can only be a birth cell. The cell (0,n−1) requested in the newest column at each step is free in the five-colour base, and afterwards it is the intersection of the newly born column with an old row, hence free. So at every step at most one cell has to be discarded, and each step supplies exactly the n−1 words needed.

Hence a four-peg last-pair policy exists for every n ≥ 5. An unbounded-memory strategy can run the one-line policy as it is, so b(4,c) ≤ b₁(4,c) ≤ c+3. Together with the lower bound of Section 1, equality follows. □

## 8. Reproduction and scope

Unpack the companion archive and run the following in its directory. Only standard Python 3 is used. verify.py does not call a strategy search; it recomputes from the definitions the scores, sizes and budgets of the local sequences, the small fixed trees, the five-colour seed and the initial diagonals. The SHA-256 list confirms the identity of the distributed files.

```sh
shasum -a 256 -c SHA256SUMS
python3 -B verify.py
python3 -B verify.py --replay
```

The second Python command replays the actual strategies using tables/ and the five-colour seed. In a separate regression **all 327,015 games** for 5 to 17 colours were replayed using only the last question and its score; of the 83,521 games with 17 colours, 7,509 ended at the 20th question. The columns of replay.txt are the number of colours, the number of secrets, the actual worst case, and the number of secrets attaining it. A separate SAT check for 9 to 36 colours examined finite witnesses of the free questions needed by the induction; it is an experiment. The step that removes any bound on the number of colours in the general theorem is the birth-number argument of Section 7.

Priority against later literature remains open. The original authors' existence question, whether memory loss occurs for some number of pegs or with white-peg answers, is also open.
