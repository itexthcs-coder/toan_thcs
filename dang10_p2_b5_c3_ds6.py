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

def bt_dang10_p2_b5_c3_ds6(self):
    p = random.choice([3, 5, 7])
    a = random.randint(2, 6)
    # x - a in {-p, -1, 1, p} => x in {a - p, a - 1, a + 1, a + p}
    sols = sorted([a - p, a - 1, a + 1, a + p])
    sum_sols = sum(sols)  # always 4*a
    noidungcauhoi = "Xét các số nguyên $x$ thỏa mãn $%s \\;\\vdots\\; (x - %s)$." % (p, a)
    list_nb = [
        ("\\True Hiệu $(x - %s)$ phải là một ước nguyên của $%s$" % (a, p),
         "Theo định nghĩa ước và bội: vì $%s \\;\\vdots\\; (x - %s)$ nên $(x - %s)$ là ước của $%s$." % (p, a, a, p)),
        ("Tập hợp các ước của $%s$ chỉ có hai số là $1$ và $%s$" % (p, p),
         "Sai vì trong tập số nguyên $\\mathbb{Z}$, $%s$ có $4$ ước là $-%s; -1; 1; %s$." % (p, p, p))
    ]
    list_th = [
        ("\\True Có tất cả $4$ số nguyên $x$ thỏa mãn điều kiện đã cho",
         "Ứng với $4$ ước $-%s; -1; 1; %s$ của $%s$, ta tìm được $4$ giá trị là $x \\in \\{%s\\}$." % (p, p, p, "; ".join(str(v) for v in sols))),
        ("Giá trị $x = %s$ là một nghiệm thỏa mãn điều kiện trên" % a,
         "Sai vì khi $x = %s$ thì $x - %s = 0$, mà $%s$ không chia hết cho $0$." % (a, a, p))
    ]
    if sols[0] < 0:
        vd_f = ("Tất cả các giá trị $x$ tìm được đều là số nguyên dương",
                "Sai vì giá trị nhỏ nhất $x = %s < 0$." % sols[0])
    else:
        vd_f = ("Giá trị nguyên $x$ lớn nhất thỏa mãn là $%s$" % (sols[-1] + 2),
                "Sai vì giá trị lớn nhất đúng là $x = %s$." % sols[-1])
    list_vd = [
        ("\\True Giá trị nguyên $x$ nhỏ nhất thỏa mãn là $%s$" % sols[0],
         "Khi $x - %s = -%s$, ta được giá trị nhỏ nhất $x = %s$." % (a, p, sols[0])),
        vd_f
    ]
    list_vdc = [
        ("\\True Tổng tất cả các số nguyên $x$ tìm được bằng $%s$" % sum_sols,
         "Ta có $(%s) + %s + %s + %s = %s$." % (sols[0], sols[1], sols[2], sols[3], sum_sols)),
        ("Tổng tất cả các số nguyên $x$ tìm được bằng $0$",
         "Sai vì tổng các nghiệm là $%s$." % sum_sols)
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
