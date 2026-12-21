# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 13:45:00 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from collections import Counter
from random import sample

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def unique_wrongs(correct, candidates):
    seen = {correct}
    res = []
    for c in candidates:
        if c not in seen:
            seen.add(c)
            res.append(c)
        if len(res) == 3:
            break
    offset = 1
    while len(res) < 3:
        cand = correct + offset
        if cand not in seen:
            seen.add(cand)
            res.append(cand)
        offset = -offset if offset > 0 else (-offset + 1)
    return res

def bt_dang16_p1_b5_c3_ds6(self):
    # Examples: 15 -> (1, -5) sum=-4; (3, -5) sum=-2; (15, -3) sum=12; (-1, 5) sum=4
    cases = [
        (15, 1, -5, -4),
        (15, 3, -5, -2),
        (12, 2, -6, -4),
        (18, 3, -9, -6),
        (20, 2, -10, -8),
        (24, 3, -8, -5)
    ]
    n, u1, u2, s_sum = random.choice(cases)
    ans = u1 * u2
    wr_vals = unique_wrongs(ans, [-ans, n, -n])
    da = "$%s$" % ans
    wrongs = ["$%s$" % w for w in wr_vals]
    noidungcauhoi = "Hai ước nguyên khác nhau của $%s$ có tổng bằng $%s$ thì có tích bằng bao nhiêu?" % (n, s_sum)
    loigiai = "Các ước của $%s$ là $\\pm 1; \\dots; \\pm %s$. Hai ước có tổng bằng $%s$ là $%s$ và $%s$ (vì $%s + (%s) = %s$).\\\\Tích của hai ước đó là $%s \\cdot (%s) = %s$." % (n, n, s_sum, u1, u2, u1, u2, s_sum, u1, u2, ans)

    list_1 = wrongs + ["\\True " + da]
    random.shuffle(list_1)
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\choice \n'
        '{' + str(list_1[0]) + '}\n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
