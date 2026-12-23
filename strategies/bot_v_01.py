class Bot:
  name="shiven_secondbot"

  def reset(self,seat,config,seed):
    self.seat=seat
    self.config=config
    self.opening_midpoint={}

  def bid(self,obs,offered):
    return {}

  def quote(self,obs):
    fair_value=obs.k_mine
    width=obs.spread_cap
    bid=fair_value-width//2
    ask=fair_value+(width-width//2)
    return (bid,ask)

  def get_fair_value(self,obs,quote):
    if obs.is_maker:
      return float(obs.k_mine)

    if obs.round not in self.opening_midpoint[obs.round]:
      self.opening_midpoint[obs.round]=(quote[0]+quote[1])/2

    opponent_estimate=self.opening_midpoint[obs.round]
    return obs.k_mine+opponent_estimate

  def respond(self,obs,quote,turn):
    bid,ask=quote

    fair_value=self.get_fair_value(obs,quote)
    if fair_value>ask:
      return "ACCEPT_BUY"
    if fair_value<bid:
      return "ACCEPT SELL"

    old_width=ask-bid
    new_width=max(0,old_width-self.config.MIN_REDUCTION)
    centre=max(bid,min(round(fair_value),ask-new_width))
    new_bid=centre
    new_ask=centre+new_width
    return ("COUNTER",new_bid,new_ask)

  def use_transform(self,obs):
    return False