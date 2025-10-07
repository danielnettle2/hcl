# pages.py
from otree.api import Page, WaitPage
from .models import Player, Group, C

class MatchWaitPage(WaitPage):
    group_by_arrival_time = True
    def is_displayed(self):
        return self.player.round_number == 1

class Choice(Page):
    form_model = 'player'
    form_fields = ['choice']

    def is_displayed(self):
        # colour was set on the wait page; mirror to model each round
        col = self.player.participant.vars.get('color')
        if col in ('yellow', 'green'):
            self.player.color = col
        return True

    def vars_for_template(self):
        p = self.player
        my_color = p.color  # use the model field in the template

        if p.round_number == 1:
            return dict(show_avgs=False, my_color=my_color)

        prev_subsession = p.subsession.in_round(p.round_number - 1)
        prev_players = prev_subsession.get_players()

        grapes_vals = [pp.payoff_this_round for pp in prev_players
                       if pp.color == my_color and pp.choice == 'A']
        potatoes_vals = [pp.payoff_this_round for pp in prev_players
                         if pp.color == my_color and pp.choice == 'B']

        def mean(xs):
            return sum(xs) / len(xs) if xs else None

        return dict(
            show_avgs=True,
            my_color=my_color,
            avg_prev_grapes=mean(grapes_vals),
            avg_prev_potatoes=mean(potatoes_vals),
            n_prev_grapes=len(grapes_vals),
            n_prev_potatoes=len(potatoes_vals),
        )

class ResultsWaitPage(WaitPage):
    after_all_players_arrive = 'set_payoffs'

class Results(Page):
    def vars_for_template(self):
        player: Player = self.player
        other = player.get_others_in_group()[0]
        rounds = player.in_rounds(1, player.round_number)
        return dict(
            my_decision_code=player.choice,
            my_decision_label=player.get_choice_display(),
            other_decision_code=other.choice,
            other_decision_label=other.get_choice_display(),
            round_payoff=player.payoff_this_round,
            cumulative_app=sum(r.payoff_this_round for r in rounds),
            cumulative_session=player.participant.payoff,
        )

class EndOfRoundSync(WaitPage):
    wait_for_all_groups = True
    title_text = "Waiting for other pairs…"
    body_text = "The next round will begin when all pairs have finished."
    def is_displayed(self):
        return self.player.round_number < C.NUM_ROUNDS

class SessionEnd(Page):
    def is_displayed(self):
        return self.player.round_number == C.NUM_ROUNDS

page_sequence = [MatchWaitPage, Choice, ResultsWaitPage, Results, EndOfRoundSync, SessionEnd]
