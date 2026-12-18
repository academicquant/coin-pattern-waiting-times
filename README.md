# Coin pattern waiting times in Python: why HH takes 6 flips and HT takes 4

If you flip a fair coin until you see HT, you'll need 4 flips on average, whereas for HH you'll need 6. I got that wrong the first time I was asked, because both patterns come up a quarter of the time on any two flips and so I assumed that the waits had to be the same. This repository works the answer out for any pattern of heads and tails, and it does it in a few different ways so that you don't have to take my word (or Conway's) for it.

```python
from patterns import expected_flips, expected_flips_by_chain, probability_second_first

expected_flips("HT")                       # 4
expected_flips("HH")                       # 6
expected_flips("HHH")                      # 14
expected_flips_by_chain("HTH")             # Fraction(10, 1)
probability_second_first("HHH", "THH")     # Fraction(7, 8)
```

## How it works

The short method looks at how the pattern overlaps with itself. For every length at which the start of the pattern matches its own end you take 2 multiplied by itself that many times, and then you add those numbers up (the full length always counts as a match). HH matches itself at lengths 1 and 2, so it's 2 + 4 = 6, whereas HT only matches at length 2 and so it's 4. I think the intuition is that a failed attempt at HH throws you right back to the start, while a failed attempt at HT leaves you still holding a head.

However, I didn't want to trust a formula that looks like a trick, so `expected_flips_by_chain` gets the same number the long way. It keeps track of how much of the pattern you're currently holding, writes down one equation for each of those states and solves them exactly in fractions.

There's also Penney's game, where two people each pick a pattern and the one whose pattern shows up first wins. `probability_second_first("HHH", "THH")` gives 7/8, because the only way that HHH can come first is if the very first three flips are all heads. The result I like most is a stranger one, though. THTH takes 20 flips to appear on its own and HTHH takes 18, and yet THTH comes before HTHH 9 times in 14 (so the slower pattern is the one that usually wins).

## Tests

You can run them with `python3 -m unittest test_patterns` and you'll only need the standard library. The main test checks that the overlap sum and the exact chain agree for every pattern up to 9 flips long, which is 1,022 patterns. Also, there's a test that the wait doesn't change when you swap heads and tails or read the pattern backwards. The Penney odds are compared with 40,000 simulated games for each of four pairs, and I may be wrong but I think that's enough to catch a mistake in the odds.

## More practice

If you'd like more questions like this one, I've written probability questions with worked answers at https://academicquant.co.uk/quant-questions-probability?utm_source=github&utm_medium=post&utm_campaign=github-coin-pattern-waiting-times

MIT licence.
