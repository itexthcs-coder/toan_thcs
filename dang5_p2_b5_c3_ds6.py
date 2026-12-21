# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 14:15:00 2024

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

def bt_dang5_p2_b5_c3_ds6(self):
    pairs = [(30, -42, 6), (18, -24, 6), (15, -25, 5), (20, -30, 10), (24, -36, 12)]
    a, b, g = random.choice(pairs)
    pos_cd = [d for d in range(1, g + 1) if g % d == 0]
    all_cd = sorted([-d for d in pos_cd] + pos_cd)
    noidungcauhoi = "Xét các ước chung của hai số nguyên $%s$ và $%s$." % (a, b)
    list_nb = [
        ("\\True Các ước chung dương của $%s$ và $%s$ là %s" % (a, b, "; ".join("$%s$" % v for v in pos_cd)),
         "Vì ƯCLN$(%s; %s) = %s$, nên các ước chung dương chính là các ước dương của $%s$." % (a, -b, g, g)),
        ("Số $-1$ không phải là ước chung của $%s$ và $%s$" % (a, b),
         "Sai vì mọi số nguyên đều chia hết cho $-1$, nên $-1$ là ước chung của $%s$ và $%s$." % (a, b))
    ]
    list_th = [
        ("\\True Có tất cả $%s$ ước chung nguyên của $%s$ và $%s$" % (len(all_cd), a, b),
         "Tập hợp các ước chung của $%s$ và $%s$ là $\\{%s\\}$, gồm $%s$ phần tử." % (a, b, "; ".join(str(v) for v in all_cd), len(all_cd))),
        ("Số $%s$ là một ước chung của $%s$ và $%s$" % (g + 2, a, b),
         "Sai vì $%s$ không phải là ước của cả $%s$ và $%s$." % (g + 2, a, b))
    ]
    list_vd = [
        ("\\True Ước chung nhỏ nhất của $%s$ và $%s$ là $-%s$" % (a, b, g),
         "Vì ước chung lớn nhất là $%s$, nên số đối $-%s$ là ước chung nhỏ nhất." % (g, g)),
        ("Ước chung lớn nhất của $%s$ và $%s$ là $%s$" % (a, b, 2 * g),
         "Sai vì ước chung lớn nhất của $%s$ và $%s$ là $%s$." % (a, b, g))
    ]
    list_vdc = [
        ("\\True Tổng tất cả các ước chung của $%s$ và $%s$ bằng $0$" % (a, b),
         "Các ước chung gồm các cặp số đối nhau nên tổng bằng $0$."),
        ("Hiệu giữa ước chung lớn nhất và ước chung nhỏ nhất của $%s$ và $%s$ bằng $0$" % (a, b),
         "Sai vì $%s - (-%s) = %s$." % (g, g, 2 * g))
    ]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c_nb = random.choice(list_nb)
        c_th = random.choice(list_th)
        c_vd = random.choice(list_vd)
        c_vdc = random.choice(list_vdc)
        answers = [c_nb[0], c_th[0], c_vd[0], c_vdc[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    solutions = [c_nb[1], c_th[1], c_vd[1], c_vdc[1]]
    combined = list(zip(answers, solutions))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers[0]) + '}\n'
        '{' + str(shuffled_answers[1]) + '}\n'
        '{' + str(shuffled_answers[2]) + '}\n'
        '{' + str(shuffled_answers[3]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions[0]) + '\n'
        '\\item ' + str(shuffled_solutions[1]) + '\n'
        '\\item ' + str(shuffled_solutions[2]) + '\n'
        '\\item ' + str(shuffled_solutions[3]) + '\n'
        '\\end{enumEX}\n'
        '} \n'
        '\\end{ex}\n'
        '\\end{minipage} \n\n'
    )
    return content
