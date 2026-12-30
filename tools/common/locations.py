"""Where the blog folder is: one place for every tool in tools/.

Scripts import ROOT instead of working it out again from __file__.
"""

import os

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOT = os.path.join(REPO, "blog")
