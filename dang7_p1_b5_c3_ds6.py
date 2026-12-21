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

def bt_dang7_p1_b5_c3_ds6(self):
    b = random.randint(3, 12)
    a = b * random.randint(4, 10)
    case = random.choice([1, 2])
    if case == 1:
        noidungcauhoi = "Biết số nguyên $%s$ là một ước của số nguyên $-%s$. Số nào sau đây chắc chắn cũng là một ước của $-%s$?" % (b, a, a)
        ans = -b
        wr_vals = unique_wrongs(ans, [b + 1, a + b, -(a + 1)])
        loigiai = "Theo nhận xét: nếu $b$ là một ước của $a$ thì $-b$ cũng là một ước của $a$. Do đó $-%s$ cũng là ước của $-%s$." % (b, a)
    else:
        m = b * random.randint(3, 9)
        noidungcauhoi = "Biết số nguyên $%s$ là một bội của số nguyên $-%s$. Số nào sau đây chắc chắn cũng là một bội của $-%s$?" % (m, b, b)
        ans = -m
        wr_vals = unique_wrongs(ans, [m + 1, m - 1, -m - 1])
        loigiai = "Theo nhận xét: nếu $a$ là một bội của $b$ thì $-a$ cũng là một bội của $b$. Do đó $-%s$ cũng là bội của $-%s$." % (m, b)
    da = "$%s$" % ans
    wrongs = ["$%s$" % w for w in wr_vals]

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
