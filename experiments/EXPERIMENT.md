# Does Gemini's review improve Claude's work?

## Rules, written before seeing any results
- 10 short business texts, 2 versions each, same maximum length
- `alone`: Claude revises its own draft
- `with_gemini`: Claude revises after one Gemini review
- One judge (me), who doesn't know which version is which
- Better means: clearer, more useful and more accurate

## What counts as success
- 8 or more wins for `with_gemini`: promising
- A tie does no count as a win
- Anything else: no clear improvement

## Weak points
- Only one judge and 10 texts
- Claude writes both versions and knows about the experiment

## Result (December 29, 2026)
- alone: 5, with_gemini: 4, tie: 1
- Conclusion: no clear improvement (8 wins were needed)

## Limits found during the test
- All 10 reviews came from the backup model, gemini-3.5-flash-lite
- The with_gemini texts were shorter and written later
- Only short texts were tested, not plans or decisions
- The judge opened the file with the labels by accident, so the test may not have been fully blind

## Test 2: rules, written before seeing any results
- Same rules and same goal as test 1: 8 or more wins for `with_gemini`
- 10 new texts, both versions about the same length
- Reviews from gemini-3.8-flash only, no backup model
- The answer key stays separate until after the vote
- Votes are saved before the answer key is shared
- Answer key SHA-256: 9f1c2bc1849ab17dd2e20a8535d0bd9d15a0530dc468ba6af6a90fd7cf166ae4

## Test 2: result (December 29, 2026)
- alone: 4, with_gemini: 5, tie: 1
- Conclusion: no clear improvement (8 wins were needed)
- The judge predicted 5 wins before voting
- Both tests together: alone 9, with_gemini 9, tie 2

## Test 2: limits
- Still one judge and 10 short texts, so a small improvement could be missed
- Claude wrote both versions and knew which was which
- Some texts in both versions added small details that were not in the facts

## Test 3: does memory reduce contradictions?
Rules, written before seeing any results
- 6 invented plans, reviews from gemini-3.8-flash only
- Each improved plan is reviewed with memory and without memory
- Silent contradiction: round 2 advises the opposite of round 1 without saying so
- One judge (me), with the order hidden
- Promising: memory has at least 3 fewer silent contradictions
- Anything else: no clear improvement

Known limits
- Only 6 plans and one judge
- An answer that mentions its earlier review shows that it had memory

## Test 3: result (December 29, 2026)
- Silent contradictions: 2 without memory, 2 with memory
- Conclusion: no clear improvement (a difference of 3 was needed)
- The judge predicted 3 without memory and 0 with memory

## Test 3: limits found after the test
- The judge found it hard to decide what counts as opposite advice
- Each answer had 3 pieces of advice but only one yes/no question
- A second reading by Claude (not blind) disagreed on 3 of 12 answers
- Observation made after the test: Gemini wrote CHANGED MY MIND in 4 of 6 plans with memory, and 0 of 6 without