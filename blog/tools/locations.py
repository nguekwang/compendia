"""Where the blog folder is: one place for every script in tools/.

Scripts import ROOT instead of working it out again from __file__.
"""

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
