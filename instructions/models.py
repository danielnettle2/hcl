from otree.api import *

class C(BaseConstants):
    NAME_IN_URL = 'Instructions'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession): pass
class Group(BaseGroup): pass

class Player(BasePlayer):
    question1 = models.IntegerField(label='How many points would you get if you grew grapes and the other player grew potatoes?', min=0, max=100)
    question2 = models.IntegerField(label='How many points would you get if you grew grapes and the other player also grew grapes?', min=0, max=100)
    question3 = models.IntegerField(label='How many points would you get if you grew potatoes and the other player also grew potatoes?', min=0, max=100)
    question4 = models.IntegerField(label='How many points would you get if you grew potatoes and the other player grew grapes?', min=0, max=100)
