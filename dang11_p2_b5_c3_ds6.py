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

def bt_dang11_p2_b5_c3_ds6(self):
    p = random.choice([3, 5, 7])
    b = random.randint(1, 4)
    a = b + p
    # x + a = (x + b) + p => (x + a) : (x + b) <=> p : (x + b)
    sols = sorted([-p - b, -1 - b, 1 - b, p - b])
    noidungcauhoi = "Xét các số nguyên $x$ ($x \\neq -%s$) thỏa mãn $(x + %s) \\;\\vdots\\; (x + %s)$." % (b, a, b)
    list_nb = [
        ("\\True Có thể viết phân tích $x + %s = (x + %s) + %s$" % (a, b, p),
         "Vì $%s = %s + %s$ nên $x + %s = (x + %s) + %s$." % (a, b, p, a, b, p)),
        ("Điều kiện $(x + %s) \\;\\vdots\\; (x + %s)$ tương đương với $(x + %s) \\;\\vdots\\; %s$" % (a, b, b, p),
         "Sai vì phải là $%s \\;\\vdots\\; (x + %s)$ (tức $(x + %s)$ là ước của $%s$)." % (p, b, b, p))
    ]
    list_th = [
        ("\\True Để $(x + %s) \\;\\vdots\\; (x + %s)$ thì $(x + %s)$ phải là ước nguyên của $%s$" % (a, b, b, p),
         "Vì $(x + %s) \\;\\vdots\\; (x + %s)$ và $x + %s = (x + %s) + %s$, nên $%s \\;\\vdots\\; (x + %s)$." % (b, b, a, b, p, p, b)),
        ("Chỉ có $2$ số nguyên $x$ thỏa mãn điều kiện trên",
         "Sai vì $%s$ có $4$ ước nguyên là $\\pm 1; \\pm %s$ nên tìm được $4$ giá trị của $x$." % (p, p))
    ]
    list_vd = [
        ("\\True Có đúng $4$ số nguyên $x$ thỏa mãn điều kiện bài toán",
         "Từ $x + %s \\in \\{-%s; -1; 1; %s\\}$, ta tìm được $x \\in \\{%s\\}$ gồm $4$ số nguyên." % (b, p, p, "; ".join(str(v) for v in sols))),
        ("Số $x = %s$ là một nghiệm thỏa mãn bài toán" % (-b),
         "Sai vì $x \\neq -%s$ (không thể chia cho $0$)." % b)
    ]
    list_vdc = [
        ("\\True Trong các giá trị $x$ tìm được, có một số nguyên dương duy nhất là $%s$" % sols[-1] if sols[-2] <= 0 else "\\True Tổng tất cả các giá trị $x$ tìm được bằng $%s$" % sum(sols),
         "Với các nghiệm $%s$, khẳng định này hoàn toàn đúng." % "; ".join(str(v) for v in sols)),
        ("Giá trị lớn nhất của $x$ là $%s$" % (sols[-1] + p),
         "Sai vì giá trị lớn nhất của $x$ là $%s$." % sols[-1])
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
