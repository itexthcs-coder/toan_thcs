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

def bt_dang5_p2_b3_c3_ds6(self):
    m = random.randint(1200, 2900)
    n = random.randint(3100, 4800)
    a = random.randint(30, 85)
    b = random.randint(15, 65)
    c = random.randint(10, 45)
    d = random.randint(20, 60)
    ans = a - b + c - d
    expr = "(-%s + %s) + (%s - %s) - (%s - %s) + (%s - %s)" % (m, a, m, b, n, c, n, d)
    noidungcauhoi = "Cho biểu thức $S = %s$." % expr
    list_nb = [
        ("\\True Khi bỏ dấu ngoặc biểu thức $-(%s - %s)$, ta được $-%s + %s$" % (n, c, n, c),
         "Trước ngoặc có dấu $-$ nên đổi dấu cả hai số hạng: $-(%s - %s) = -%s + %s$." % (n, c, n, c)),
        ("Khi bỏ dấu ngoặc biểu thức $-(%s - %s)$, ta được $-%s - %s$" % (n, c, n, c),
         "Sai vì quên đổi dấu của $-%s$ thành $+%s$." % (c, c))
    ]
    list_th = [
        ("\\True Tổng của bốn số hạng hàng nghìn $(-%s + %s - %s + %s)$ bằng $0$" % (m, m, n, n),
         "Ta nhóm hai cặp số đối nhau: $(-%s + %s) + (-%s + %s) = 0 + 0 = 0$." % (m, m, n, n)),
        ("Sau khi bỏ ngoặc, các số hạng hàng nghìn triệt tiêu không hết mà còn $%s$" % (2 * m),
         "Sai vì $-%s + %s = 0$ và $-%s + %s = 0$." % (m, m, n, n))
    ]
    list_vd = [
        ("\\True Biểu thức $S$ rút gọn thành $(%s - %s) + (%s - %s)$" % (a, b, c, d),
         "Sau khi bỏ ngoặc và triệt tiêu $0$, phần còn lại là $%s - %s + %s - %s = (%s - %s) + (%s - %s)$." % (a, b, c, d, a, b, c, d)),
        ("Sau khi triệt tiêu các số hàng nghìn, phần còn lại là $%s - %s - %s - %s$" % (a, b, c, d),
         "Sai vì $-(%s - %s) = -%s + %s$, nên dấu của $%s$ phải là $+%s$." % (n, c, n, c, c, c))
    ]
    list_vdc = [
        ("\\True Giá trị của $S$ bằng $%s$" % ans,
         "Ta có $S = (%s - %s) + (%s - %s) = %s + %s = %s$." % (a, b, c, d, a - b, c - d, ans)),
        ("Giá trị của $S$ bằng $%s$" % (ans - 2 * c),
         "Sai vì $S = %s$." % ans)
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
