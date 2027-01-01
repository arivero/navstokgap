# Newton's Principia: opening material

> Source: [Project Gutenberg ebook 76404](https://www.gutenberg.org/ebooks/76404), [downloaded HTML](Newton_Principia_Motte1846.html).
> Metadata: Isaac Newton, Andrew Motte translation; N. W. Chittenden's revised American edition, Daniel Adee, New York, 1846. This is not the 1687 Latin first edition.
> Extraction: selected HTML sections read through Pandoc; printed page markers retained in the original. Downloaded 2026-09-05.

## Source digest

Reading scope: Definitions I–VIII and their Scholium; Laws I–III, corollaries and Scholium; Book I, Section I, Lemmas I–XI and Scholium; Section II, Propositions I–II. Interpretation and mathematical calculations will be kept in `notes/`.

## Source-facing notes

Printed pp. 73–82 define mechanics and discuss space/time; pp. 83–94 give the laws; pp. 95–102 discuss ultimate ratios; pp. 103–106 introduce the polygonal area argument and converse. The downloaded HTML's image paths refer to upstream assets; locally preserved selected figures are indexed separately below when used. No full-book reading or first-edition textual comparison is claimed.

Selected figures: [p. 90 projectile](images/i_090a.jpg), [p. 104 central polygon](images/i_104.jpg), downloaded from the edition's `images/` directory and visually inspected. Other source images remain upstream. Where equations extracted as empty brackets, the Wilkins Section I PDF was consulted. The closing Scholium extends onto p. 103.

Coordinator rereading, 2026-09-07, for B11 fallback: closing Scholium pp. 102–103
and Proposition I pp. 103–104. Newton presents and answers the objection to
ultimate proportions, distinguishes limits from least determinate magnitudes,
and uses the limiting polygon in the area-law argument. This passage-level
check supports attribution; the modern receding-centre derivation has its own
[draft audit](../notes/newton-insertion-action.md#a-genuine-receding-centre-subtract-before-taking-the-limit).

## Recoil and the centre of force

The [Definition II passage](Newton_Principia_Motte1846.html#Page_73)
specifies quantity of motion by velocity and quantity of matter.
[Laws I–III](Newton_Principia_Motte1846.html#Page_83) and
[Corollary IV](Newton_Principia_Motte1846.html#Page_87) distinguish
directed changes of momentum from the motion of the common centre.
In the [Scholium, pp. 92–93](Newton_Principia_Motte1846.html#Page_92)
Newton interposes an obstacle between attracting bodies. He counts
the obstacle in the isolated system and invokes Law I against spontaneous
acceleration of that whole. At the [opening of Book I, Section XI,
p. 194](Newton_Principia_Motte1846.html#Page_194), he returns from the
immovable centre to mutual attractions by invoking Law III and
Corollary IV.

The 1713 text was checked separately in the Newton Project TEI witnesses.
[NATP00081, ¶¶1–6](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00081#par1)
includes the three laws, [¶17](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00081#par17)
the common-centre corollary, and [¶26](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00081#par26)
the obstacle argument. [NATP00082, ¶396](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00082#par396)
qualifies the immovable centre with *quale tamen vix extat in rerum natura*.
Reading on 12 December 2026: selected passages in the held English HTML
and in the archived [Laws XML](https://github.com/arivero/newtonlean/blob/c2072ad85616ec24f9920379268ce9c9280d56ab/docs/m1/NATP00081.xml#L65-L104)
and [Book I XML](https://github.com/arivero/newtonlean/blob/c2072ad85616ec24f9920379268ce9c9280d56ab/docs/m1/NATP00082.xml#L641-L645).
The argument protects the motion of the whole. Stability of the
internal relative displacement in a ground state is an additional
premise in the [modern comparison](../notes/three-continuum-limits.md).

## Corollary 1 to Proposition XIII

On 11 October 1709 Newton sent Roger Cotes a proposed addition to
Book I, Proposition XIII, Corollary 1. Given a focus, contact point
and tangent, he discusses a conic with the prescribed curvature. He
then invokes the uniqueness of the tangent orbit under the same force.
In the following lines Newton thanks Cotes for corrections to two
theorems in *De Quadratura*. The letter documents Newton's own request
for the change during preparation of the second edition. [Edleston,
Letter III, printed pp. 4–5](Edleston1850_NewtonCotes_LetterIII.pdf)
(facsimile), [Letter III transcription](Edleston1850_NewtonCotes_LetterIII.md#printed-page-5)
(full letter) and [Cambridge correspondence, letter 766](https://doi.org/10.1017/9781108642453.007)
(catalog entry).

- **London, 1687.** Corollary 1 states the inverse-square conic
  conclusion for a given launch. It ends after the converse. At the
  end of Corollary 2 Newton excepts straight descent to the centre.
  [Book I, XIII.1–2, paragraphs 109–110](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00077#par109).
- **Cambridge, 1713.** The curvature and tangency argument now follows
  the earlier conclusion. Compared with Edleston's letter text, the
  print changes both instances of *et* to ampersands, changes case
  and punctuation, and adds *centripeta* after *eadem vi*. The
  launch speed was specified earlier in the corollary.
  Corollary 2 retains the rectilinear exception. [Book I, XIII.1–2,
  paragraphs 140–141](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00082#par140).
- **London, 1726.** Newton expressly couples the speed with the force
  in determining curvature and again in the final uniqueness statement.
  The held Motte–Chittenden English, printed p. 120, reflects this later
  wording. [Book I, XIII.1–2, paragraphs 130–131](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00087#par130)
  and [held English text, p. 120](Newton_Principia_Motte1846.html#Page_120).

The diplomatic passages and the held English paragraph were checked
on 18 November 2026. The Latin comparison was checked against the
archived print of Edleston on 26 November 2026. Any inference about
the cause of delays in printing requires separate correspondence and
chronology. In Book I, Section XII, Newton separately treats the attraction of spherical shells
and the interior and exterior of balls. These results determine the
radial force of a given nonnegative spherical source. [1713, Propositions
LXX–LXXIV](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00082#par469)
(shell-theorem statements).

## Position on an ellipse at an assigned time

Book I, Proposition XXXI poses the problem of finding where a body on
a given ellipse will be at an assigned time. This supplies the historical
question behind the Kepler clock. The probability law used for a
stationary ensemble is a modern construction. [Cambridge, 1713,
Proposition XXXI, paragraph 286](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00082#par286)
and [Motte–Chittenden, 1846, printed p. 156](Newton_Principia_Motte1846.html#i_156)
(proposition statements).

## Near-circular apsides in Proposition XLV

The Cambridge 1713 edition, Book I, Proposition XLV, Problem XXXI,
Example 2, writes inward force proportional to $A^{n-3}$ for
distance $A$. The angle from upper to lower apsis in the limit
of a circle is $180^\circ/\sqrt n$ in the oscillatory case $n>0$.
Newton gives $n=4$ and $90^\circ$ for a linear force, and $n=2$
and $127^\circ16'45''$ for a force inverse in the distance. The
inverse-square exponent gives $n=1$ and $180^\circ$.
The diplomatic text supplies the formulas missing from the held
English HTML extraction. [Cambridge, 1713, printed pp. 127–128,
Example 2](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00082#par353)
and [Motte–Chittenden, 1846, printed p. 178](Newton_Principia_Motte1846.html#Page_178)
(passages).

In modern radial variational notation the circular angular frequency
is $\Omega$ and the radial frequency $\nu$ satisfies
$\nu/\Omega=\sqrt n$. This is the ratio of the two frequencies
deduced from the angle accumulated in half a radial period. It is
the historical antecedent for the frequency comparison used in
the [thermal note](../notes/thermal-action-central-force.md#entropy-of-the-three-oscillator-comparisons).

## Mathematical time and similar motions

Motte–Chittenden, 1846, passages. In the [Scholium to the Definitions,
pp. 77–79](Newton_Principia_Motte1846.html#Page_77), Newton treats
motions as potentially unequal measures of duration and discusses
their correction. [Lemma X, pp. 99–100](Newton_Principia_Motte1846.html#Page_99)
compares initial departures under forces. [Book I, Proposition LXXII,
Corollaries 1 and 3, p. 220](Newton_Principia_Motte1846.html#Page_220)
gives the equal-period comparison and extends the attraction scaling
to like solids of equal density. [Book II, Proposition XXXII,
pp. 323–324](Newton_Principia_Motte1846.html#Page_323) gives conditions
for similar motions in proportional times. The recoiling clocks and
the requirement of [reproducibility at rest](../notes/two-clocks-at-release.md)
are modern constructions.
