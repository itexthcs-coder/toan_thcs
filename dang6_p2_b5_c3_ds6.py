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

def bt_dang6_p2_b5_c3_ds6(self):
    k = random.choice([4, 5, 6])
    lo = -k * random.randint(3, 4)
    hi = k * random.randint(4, 5)
    elems = [x_v for x_v in range(lo, hi) if x_v % k == 0]
    m_min = elems[0]
    m_max = elems[-1]
    m_sum = sum(elems)
    noidungcauhoi = "Cho tập hợp $M = \\{x \\in \\mathbb{Z} \\mid x \\;\\vdots\\; %s \\text{ và } %s \\le x < %s\\}$." % (k, lo, hi)
    list_nb = [
        ("\\True Phần tử $0$ thuộc tập hợp $M$",
         "Vì $0 \\;\\vdots\\; %s$ và $%s \\le 0 < %s$ nên $0 \\in M$." % (k, lo, hi)),
        ("Số $%s$ thuộc tập hợp $M$" % hi,
         "Sai vì điều kiện là $x < %s$, không lấy dấu bằng tại $%s$." % (hi, hi))
    ]
    list_th = [
        ("\\True Phần tử nhỏ nhất và phần tử lớn nhất của $M$ lần lượt là $%s$ và $%s$" % (m_min, m_max),
         "Liệt kê $M = \\{%s\\}$, ta thấy phần tử nhỏ nhất là $%s$ và lớn nhất là $%s$." % ("; ".join(str(v) for v in elems), m_min, m_max)),
        ("Số $%s$ không thuộc tập hợp $M$" % (-k),
         "Sai vì $-%s \\;\\vdots\\; %s$ và $%s \\le -%s < %s$ nên $-%s \\in M$." % (k, k, lo, k, hi, k))
    ]
    list_vd = [
        ("\\True Tập hợp $M$ có tất cả $%s$ phần tử" % len(elems),
         "Số phần tử trong $M = \\{%s\\}$ là $%s$." % ("; ".join(str(v) for v in elems), len(elems))),
        ("Tập hợp $M$ có đúng $%s$ phần tử" % (len(elems) + 1),
         "Sai vì $M$ chỉ có $%s$ phần tử." % len(elems))
    ]
    list_vdc = [
        ("\\True Tổng tất cả các phần tử của tập hợp $M$ bằng $%s$" % m_sum,
         "Ghép các cặp bội đối nhau trong $M$ (tổng bằng $0$), phần còn dư cho tổng bằng $%s$." % m_sum),
        ("Tổng tất cả các phần tử của tập hợp $M$ bằng $0$",
         "Sai vì miền $-%s \\le x < %s$ không đối xứng (số dương nhiều hơn), tổng đúng là $%s$." % (-lo, hi, m_sum))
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
