# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 11:20:00 2024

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

def bt_dang2_p2_b3_c3_ds6(self):
    a = random.randint(18, 55)
    b = random.randint(25, 70)
    c = random.randint(10, 40)
    while b == c or abs(b - c) < 3:
        c = random.randint(10, 40)
    m_val = a + (b - c)
    n_val = a - (b - c)
    diff_mn = m_val - n_val
    noidungcauhoi = "Cho hai biểu thức $M = %s + (%s - %s)$ và $N = %s - (%s - %s)$." % (a, b, c, a, b, c)
    list_nb = [
        ("\\True Khi bỏ dấu ngoặc, $M = %s + %s - %s$" % (a, b, c),
         "Trước ngoặc là dấu $+$, ta giữ nguyên dấu các số hạng trong ngoặc: $M = %s + %s - %s$." % (a, b, c)),
        ("Khi bỏ dấu ngoặc, $N = %s - %s - %s$" % (a, b, c),
         "Sai vì trước ngoặc của $N$ là dấu $-$, phải đổi dấu $-%s$ thành $+%s$, tức là $N = %s - %s + %s$." % (c, c, a, b, c))
    ]
    list_th = [
        ("\\True Giá trị của biểu thức $M$ bằng $%s$" % m_val,
         "Ta có $M = %s + %s - %s = %s$." % (a, b, c, m_val)),
        ("Giá trị của biểu thức $N$ bằng $%s$" % (a - b - c),
         "Sai vì $N = %s - %s + %s = %s$." % (a, b, c, n_val))
    ]
    list_vd = [
        ("\\True Hiệu $M - N$ có giá trị bằng $%s$" % diff_mn,
         "Ta có $M - N = %s - %s = %s$." % (fmt_p(m_val), fmt_p(n_val), diff_mn)),
        ("Hai biểu thức $M$ và $N$ có giá trị bằng nhau",
         "Sai vì $M = %s$ còn $N = %s$ ($%s \\neq %s$)." % (m_val, n_val, m_val, n_val))
    ]
    list_vdc = [
        ("\\True Tổng $M + N$ luôn bằng $%s$" % (2 * a),
         "Ta có $M + N = (%s + %s - %s) + (%s - %s + %s) = %s + %s = %s$." % (a, b, c, a, b, c, a, a, 2 * a)),
        ("Tổng $M + N$ bằng $%s$" % (2 * b - 2 * c),
         "Sai vì sau khi bỏ ngoặc, cặp $(%s - %s)$ và $(-%s + %s)$ triệt tiêu nhau nên $M + N = 2 \\cdot %s = %s$." % (b, c, b, c, a, 2 * a))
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
