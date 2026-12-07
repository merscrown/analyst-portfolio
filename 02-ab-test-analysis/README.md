# A/B Test Analysis: Did the New Checkout Page Improve Conversion?

## Business question
The product team changed the checkout page. Did purchase conversion increase significantly,
or is the difference just noise? And how many users are needed for a reliable conclusion?

## Data
Simulated: 10,000 users per group, baseline conversion 10%, treatment 11.5%.
> TODO: optionally use a real A/B test dataset from Kaggle and replace the generation block with a CSV read.

## Methods
- Two-proportion z-test
- Confidence interval for the difference in conversion
- Sample size calculation (alpha = 0.05, power = 80%)

## How to run
```bash
pip install numpy scipy matplotlib
python ab_test.py
```

## Key findings
> TODO: describe the result in your own words: is the effect significant, what are the uplift and the
> interval, would you ship the change or keep testing, and what risks do you see?

## Tech stack
Python, numpy, scipy, matplotlib
