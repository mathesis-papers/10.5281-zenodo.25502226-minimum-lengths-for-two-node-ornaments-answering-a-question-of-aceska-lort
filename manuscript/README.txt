Minimum lengths for two-node ornaments
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0, or run pdflatex note.tex twice.
The bibliography is in note.tex. The output is note.pdf.

Run python3 check.py with assertions enabled and no extra packages.
For 1 <= p <= 200 the script builds the directed cycles on consecutive
labels, attaches them to an edgeless base and sums all vertex weights.
Expected counts by length are 148 at 3, 51 at 4 and 1 at 8.
These finite examples illustrate the constructions in the proof.

Theorem 1 corresponds to twoNode_minimum_lengths in
https://github.com/the-omega-institute/trureturing/blob/9674800b0d85f6a1f23e365472c5003b4870eee7/D5/S3/Combinatorics/EdgeLabeling/DDMOGTwoNodeOrnaments.lean
Proposition 2 and Corollaries 3 to 5 have written proofs.

For the 21 pairs with odd p from 3 through 19 and a dividing p, check.py
also enumerates all smaller sign classes of the forced midpoint set.
It solves the balance equation for n and checks the largest admissible
order and uniqueness up to global reversal, or absence of any such order.
The check uses exact integers. The general proof is in Section 2.

