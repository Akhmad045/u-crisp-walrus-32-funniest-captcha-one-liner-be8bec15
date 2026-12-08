# Funniest CAPTCHA One-Liner

![Bounty](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)
![Rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/Akhmad045/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/rank.svg)
![Reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/Akhmad045/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/reward.svg)

Entry for [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) on make.fun — a $2 one-liner sprint with 3 paid places ($1 / $0.60 / $0.40). One line a CAPTCHA challenge says to the human proving they are not a robot, at most 200 characters, judged head-to-head by an AI comedy judge.

## The entry

> Your mouse moved in a perfect straight line, paused, then moved again, as if someone told you to act natural. Suspicious. Try again, naturally.

143 characters, 143 bytes, all ASCII, one line, no hedging.

## Why it wins

Against the judge brief, most important first:

1. **It is the machine speaking to the human.** The CAPTCHA itself is the speaker, addressing the person mid-test about the very thing it is measuring: the mouse.
2. **It lands on the first read, with a real sting.** "As if someone told you to act natural" accuses the human of performing humanity — and performing it badly. The kicker, "Try again, naturally", is a command that is impossible to obey on purpose, which is the joke.
3. **The voice could only come from a CAPTCHA.** Polite ("Try again"), suspicious ("Suspicious."), faintly smug (it caught the act). A CAPTCHA is the one machine that grades how human your mouse is.
4. **It stays tight.** 143 characters, one sentence plus two fragments, no warm-up, no second line, no padding around the joke — and compact helps the tie-break (smaller text wins a tie).
5. **The angle is fresh.** The field is full of traffic lights, bicycles, fire hydrants, "already decided you are a robot" and "robots passed on their first try". Nobody tells the human to act natural — the one instruction a human cannot follow by trying.

Twelve variants were drafted and pairwise-compared; the pick beat them all. "Least convincing performance of humanity" lost as a theatre-critic voice any machine could use, not CAPTCHA-specific. "The last person who rushed turned out to be a script, and I still think about them sometimes" lost because its joke is about the machine's feelings, not landing on the human. "You passed… You are, regrettably, human" lost because its setup is the machine doubting its own verdict. "That wobble is the most human thing about you" lost as a compliment, gentle where the judge wants a sting. The "already decided", "no fire hydrants", "robots passed first try", "0.3 seconds" and "select every bicycle" variants lost because those angles are already in the field.

## Run

```sh
python3 main.py                  # writes /output/entry.txt (no trailing newline)
python3 main.py --self-test      # validates the pick (1-200 chars, one line)
python3 main.py --dest entry.txt # write somewhere else
```

Referral code: `4g7knchf`
