# Name: Shiven Pareek
# College: NIT Hamirpur
# Roll Number: 24BMA035

class Bot:
    name = "shiven_firstbot"

    def reset(self, seat, config, seed):
        self.seat = seat
        self.config = config

    def bid(self, obs, offered):
        return {}

    def quote(self, obs):
        fair_value = obs.k_mine
        width = obs.spread_cap

        bid = fair_value - width // 2
        ask = fair_value + (width - width // 2)

        return (bid, ask)

    def respond(self, obs, quote, turn):
        bid, ask = quote
        fair_value = obs.k_mine

        if ask+1< fair_value:
            return "ACCEPT_BUY"

        if bid -1> fair_value:
            return "ACCEPT_SELL"

        old_width = ask - bid
        new_width = max(
            0,
            old_width - self.config.MIN_REDUCTION
        )

        centre = max(
            bid,
            min(round(fair_value), ask - new_width)
        )

        new_bid = centre
        new_ask = centre + new_width

        return ("COUNTER", new_bid, new_ask)

    def use_transform(self, obs):
        return False