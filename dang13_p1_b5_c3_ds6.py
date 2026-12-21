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

def bt_dang13_p1_b5_c3_ds6(self):
    pairs = [(12, -18), (15, -25), (14, -21), (18, -24), (20, -30)]
    a, b = random.choice(pairs)
    g = math.gcd(a, abs(b))
    pos_cd = [d for d in range(1, g + 1) if g % d == 0]
    all_cd = sorted([-d for d in pos_cd] + pos_cd)
    da = "$\\{%s\\}$" % "; ".join(str(v) for v in all_cd)
    wrongs = [
        "$\\{%s\\}$" % "; ".join(str(v) for v in pos_cd),
        "$\\{-%s; -1; 1; %s\\}$" % (g + 1, g + 1),
        "$\\{%s\\}$" % "; ".join(str(v) for v in sorted(all_cd + [0]))
    ]
    noidungcauhoi = "Tập hợp các ước chung của $%s$ và $%s$ là" % (a, b)
    loigiai = "Ước chung lớn nhất của $|%s| = %s$ và $|%s| = %s$ là $%s$.\\\\Các ước chung dương của $%s$ và $%s$ là $%s$. Lấy thêm các số đối, ta được tập hợp các ước chung là $\\{%s\\}$." % (a, a, b, abs(b), g, a, b, "; ".join(str(v) for v in pos_cd), "; ".join(str(v) for v in all_cd))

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
