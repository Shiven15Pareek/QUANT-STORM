# QuantStorm 2026: market-making bot (Python)

My trading bot for "Divided Oracle", the QuantStorm 2026 competition. Two bots take turns quoting and trading a contract on a hidden score. Each bot sees only its own half of the information, and the aim is to make the most profit against the opponent.

The bot is in `strategies/my_bot.py`.

## Approach

1. **Read the opponent.** Take the midpoint of their bid and ask as a signal of what they think the contract is worth.
2. **Estimate fair value.** Combine that signal with the bot's own information.
3. **Trade or counter.** Accept a quote when it looks mispriced. Otherwise counter, adjusting the quote price and spread to the estimated mispricing.

I judged the bot by its realized profit and loss.

## Run it

Needs Python 3.10 or newer and no other packages.

```bash
python backtester.py --bot1 strategies/my_bot.py --bot2 strategies/rational.py
```

## Credits

The game engine, backtester, rulebook and reference bots were written by the QuantStorm 2026 organisers. Only `strategies/my_bot.py` is my work. The full rules are in `RULEBOOK.md`, and the organisers' instructions are in `ORGANISER_README.md`.
