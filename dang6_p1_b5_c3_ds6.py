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

def bt_dang6_p1_b5_c3_ds6(self):
    b = random.choice([-9, -8, -7, -6, 6, 7, 8, 9])
    q = random.choice([-7, -5, -4, 4, 5, 7])
    a = b * q
    noidungcauhoi = "Vì $%s \\;\\vdots\\; %s$, khẳng định nào sau đây là \\textbf{đúng}?" % (a, fmt_p(b))
    da = "$%s$ là một bội của $%s$ và $%s$ là một ước của $%s$" % (a, b, b, a)
    wrongs = [
        "$%s$ là một ước của $%s$ và $%s$ là một bội của $%s$" % (a, b, b, a),
        "$%s$ không phải là bội của $%s$ vì mang dấu khác" % (a, b) if a < 0 else "$%s$ là bội duy nhất của $%s$" % (a, b),
        "$0$ không phải là bội của $%s$" % b
    ]
    loigiai = "Theo định nghĩa: khi $a \\;\\vdots\\; b$ ($a, b \\in \\mathbb{Z}, b \\neq 0$), ta gọi $a$ là một bội của $b$ và $b$ là một ước của $a$. Do đó $%s$ là bội của $%s$ và $%s$ là ước của $%s$." % (a, b, b, a)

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
