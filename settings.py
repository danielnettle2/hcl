# settings.py
import os

SESSION_CONFIGS = [
    dict(
        name='main_run',
        display_name='Instructions + Cleanapp',
        app_sequence=['instructions', 'cleanapp'],
        num_demo_participants=6,   # required by oTree; set to your cohort size
        # no players_per_group/num_rounds here; those live in each app's C
    ),
]

SESSION_CONFIG_DEFAULTS = dict(
    real_world_currency_per_point=1.00,
    participation_fee=0.00,
    doc="",
)

PARTICIPANT_FIELDS = []
SESSION_FIELDS = []

# --- required globals
LANGUAGE_CODE = 'en'
REAL_WORLD_CURRENCY_CODE = 'EUR'
USE_POINTS = True

ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = os.environ.get('OTREE_ADMIN_PASSWORD', 'admin')  # dev only

DEMO_PAGE_INTRO_HTML = ""
SECRET_KEY = 'replace-with-a-random-string'
INSTALLED_APPS = ['otree']

