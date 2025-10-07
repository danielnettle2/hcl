from otree.api import *

class Instructions(Page):
    form_model = 'player'
    form_fields = ['question1', 'question2', 'question3', 'question4']

    # Instance method, single-argument signature (values) — this is what your build is calling.
    def error_message(self, values):

        errors = {}

        # values[...] are already ints for IntegerField; if unsure, wrap with int()
        if values.get('question1') != 75:
            errors['question1'] = 'Incorrect. Try again.'
        if values.get('question2') != 0:
            errors['question2'] = 'Incorrect. Try again.'
        if values.get('question3') != 0:
            errors['question3'] = 'Incorrect. Try again.'
        if values.get('question4') != 25:
            errors['question4'] = 'Incorrect. Try again.'

        return errors  # non-empty dict blocks advance and shows inline messages


class ReadyToStart(Page):
    pass


page_sequence = [Instructions, ReadyToStart]
