# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 12:40:00 2024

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

def bt_dang2_p2_b4_c3_ds6(self):
    a = random.randint(8, 20)
    b = random.randint(3, a - 1)
    x = -a
    y = -b
    prod = x * y
    noidungcauhoi = "Cho hai số nguyên âm $x = %s$, $y = %s$ và số $z = 0$." % (x, y)
    list_nb = [
        ("\\True Tích $x \\cdot z$ bằng $0$",
         "Tích của một số nguyên bất kì với $0$ luôn bằng $0$: $(%s) \\cdot 0 = 0$." % x),
        ("Tích $x \\cdot z$ bằng $%s$" % x,
         "Sai vì mọi số nguyên nhân với $0$ đều bằng $0$.")
    ]
    list_th = [
        ("\\True Tích $x \\cdot (-1)$ bằng $%s$" % a,
         "Nhân một số nguyên với $-1$ cho kết quả là số đối của nó: $(%s) \\cdot (-1) = %s$." % (x, a)),
        ("Tích $y \\cdot (-1)$ bằng $%s$" % y,
         "Sai vì $(%s) \\cdot (-1) = %s$." % (y, b))
    ]
    list_vd = [
        ("\\True Tích $x \\cdot y$ lớn hơn cả $x$ và $y$",
         "Vì $x \\cdot y = %s > 0$, trong khi $x = %s < 0$ và $y = %s < 0$, nên $x \\cdot y > x$ và $x \\cdot y > y$." % (prod, x, y)),
        ("Tích $x \\cdot y$ nhỏ hơn $0$",
         "Sai vì tích hai số nguyên âm luôn dương ($%s > 0$)." % prod)
    ]
    list_vdc = [
        ("\\True Tích $x \\cdot (-y)$ là số nguyên âm bằng $%s$" % (-prod),
         "Ta có $-y = %s > 0$, nên $x \\cdot (-y) = (%s) \\cdot %s = %s$." % (b, x, b, -prod)),
        ("Biểu thức $x \\cdot y + x \\cdot (-y)$ bằng $%s$" % (2 * prod),
         "Sai vì $x \\cdot y + x \\cdot (-y) = %s + (%s) = 0$." % (prod, -prod))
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
