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

def bt_dang2_p2_b5_c3_ds6(self):
    cases_a = [(297, -3, -99), (324, -4, -81), (425, -5, -85)]
    cases_b = [(-396, -12, 33), (-336, -14, 24), (-468, -12, 39)]
    cases_c = [(-600, 15, -40), (-720, 18, -40), (-540, 15, -36)]
    a1, a2, qa = random.choice(cases_a)
    b1, b2, qb = random.choice(cases_b)
    c1, c2, qc = random.choice(cases_c)
    sum_abc = qa + qb + qc
    noidungcauhoi = "Cho ba phép chia số nguyên: $A = %s : (%s)$; $B = (%s) : (%s)$ và $C = (%s) : %s$." % (a1, a2, b1, b2, c1, c2)
    list_nb = [
        ("\\True Thương của phép chia $A$ bằng $%s$" % qa,
         "Hai số khác dấu nên $%s : (%s) = -(%s : %s) = %s$." % (a1, a2, a1, -a2, qa)),
        ("Thương của phép chia $A$ bằng $%s$" % (-qa),
         "Sai vì $%s$ và $%s$ khác dấu nên thương âm ($%s$)." % (a1, a2, qa))
    ]
    list_th = [
        ("\\True Thương của phép chia $B$ là số nguyên dương bằng $%s$" % qb,
         "Hai số nguyên âm chia nhau cho kết quả dương: $(%s) : (%s) = %s$." % (b1, b2, qb)),
        ("Thương của phép chia $B$ mang dấu âm",
         "Sai vì $(-) : (-) \\to (+)$, nên $B = %s > 0$." % qb)
    ]
    list_vd = [
        ("\\True Giá trị của phép chia $C$ bằng $%s$" % qc,
         "Ta có $(%s) : %s = -(%s : %s) = %s$." % (c1, c2, -c1, c2, qc)),
        ("Trong ba kết quả $A, B, C$, giá trị nhỏ nhất là $C$",
         "Sai vì $A = %s < C = %s < B = %s$." % (qa, qc, qb))
    ]
    list_vdc = [
        ("\\True Tổng $A + B + C$ có giá trị bằng $%s$" % sum_abc,
         "Ta có $A + B + C = (%s) + %s + (%s) = %s$." % (qa, qb, qc, sum_abc)),
        ("Hiệu $B - A$ bằng $%s$" % (qb + qa),
         "Sai vì $B - A = %s - (%s) = %s$." % (qb, qa, qb - qa))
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
