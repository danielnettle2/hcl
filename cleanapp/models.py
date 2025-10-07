## cleanapp/models.py
from otree.api import (
    models, BasePlayer, BaseGroup, BaseSubsession, BaseConstants,
    Currency as c, widgets
)
import random

class C(BaseConstants):
    NAME_IN_URL = 'cleanapp'
    PLAYERS_PER_GROUP = 2
    NUM_ROUNDS = 10
    MIN_START = 6  # require 6 at the first wait page before starting

class Subsession(BaseSubsession):
    def creating_session(self):
        if self.round_number == 1:
            self.session.vars.setdefault('color_counts', {'green': 0, 'yellow': 0})
            self.session.vars.setdefault('game_started', False)
        # mirror colour onto Player each round if already set
        for p in self.get_players():
            col = p.participant.vars.get('color')
            if col in ('yellow', 'green'):
                p.color = col

    # Arrival-time grouping (GAAT) – only copy in the project
    def group_by_arrival_time_method(self, waiting_players):
        sess = self.session

        # Gate round 1 until MIN_START are present (prevents starting at 2)
        if self.round_number == 1 and not sess.vars['game_started']:
            if len(waiting_players) < C.MIN_START:
                return
            sess.vars['game_started'] = True

        # Balanced, idempotent colour assignment
        counts = sess.vars['color_counts']
        for p in waiting_players:
            if p.participant.vars.get('color') not in ('yellow', 'green'):
                col = 'green' if counts['green'] <= counts['yellow'] else 'yellow'
                counts[col] += 1
                sess.vars['color_counts'] = counts
                p.participant.vars['color'] = col
                p.color = col

        # Pair yellow–green
        ys = [p for p in waiting_players if p.participant.vars['color'] == 'yellow']
        gs = [p for p in waiting_players if p.participant.vars['color'] == 'green']
        if not ys or not gs:
            return
        random.shuffle(ys); random.shuffle(gs)
        a, b = ys[0], gs[0]

        # audit (optional)
        a.partner_code = b.participant.code
        a.partner_color = b.participant.vars.get('color')
        a.partner_id_in_subsession = b.id_in_subsession

        b.partner_code = a.participant.code
        b.partner_color = a.participant.vars.get('color')
        b.partner_id_in_subsession = a.id_in_subsession

        return [a, b]

class Group(BaseGroup):
    def set_payoffs(self):
        ps = self.get_players()
        if len(ps) != 2:
            for p in ps:
                p.payoff_this_round = c(0)
                p.payoff += p.payoff_this_round
            return
        p1, p2 = ps
        if p1.field_maybe_none('choice') is None or p2.field_maybe_none('choice') is None:
            return
        if p1.choice == p2.choice:
            p1.payoff_this_round = c(0); p2.payoff_this_round = c(0)
        else:
            if p1.choice == 'A' and p2.choice == 'B':
                p1.payoff_this_round = c(75); p2.payoff_this_round = c(25)
            else:
                p1.payoff_this_round = c(25); p2.payoff_this_round = c(75)
        p1.payoff += p1.payoff_this_round
        p2.payoff += p2.payoff_this_round

class Player(BasePlayer):
    # runtime/analysis fields
    color = models.StringField(choices=['yellow', 'green'], blank=True)
    choice = models.StringField(
        choices=[['A', 'Grapes'], ['B', 'Potatoes']],
        widget=widgets.RadioSelect,
        label='What will you grow this round?',
        blank=False,
    )
    payoff_this_round = models.CurrencyField(initial=c(0))

    # pairing audit fields
    partner_code = models.StringField(blank=True)
    partner_color = models.StringField(blank=True)
    partner_id_in_subsession = models.IntegerField(blank=True)

