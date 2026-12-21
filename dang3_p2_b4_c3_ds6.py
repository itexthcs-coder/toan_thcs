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

def bt_dang3_p2_b4_c3_ds6(self):
    n = random.randint(5, 14)
    m = random.randint(4, 12)
    while m == n:
        m = random.randint(4, 12)
    k = n * m
    noidungcauhoi = "Cho biết hai số tự nhiên $n, m$ có tích bằng $%s$ ($n \\cdot m = %s$)." % (k, k)
    list_nb = [
        ("\\True Giá trị của tích $n \\cdot (-m)$ bằng $-%s$" % k,
         "Theo quy tắc nhân hai số nguyên khác dấu: $n \\cdot (-m) = -(n \\cdot m) = -%s$." % k),
        ("Giá trị của tích $n \\cdot (-m)$ bằng $%s$" % k,
         "Sai vì tích hai số nguyên khác dấu phải mang dấu âm: $-%s$." % k)
    ]
    list_th = [
        ("\\True Giá trị của tích $(-n) \\cdot (-m)$ bằng $%s$" % k,
         "Theo quy tắc nhân hai số nguyên âm: $(-n) \\cdot (-m) = n \\cdot m = %s$." % k),
        ("Giá trị của tích $(-n) \\cdot (-m)$ bằng $-%s$" % k,
         "Sai vì tích của hai số nguyên âm bằng tích hai phần số tự nhiên của chúng, tức là $%s$." % k)
    ]
    list_vd = [
        ("\\True Tổng $n \\cdot (-m) + (-n) \\cdot (-m)$ bằng $0$",
         "Ta có $n \\cdot (-m) + (-n) \\cdot (-m) = (-%s) + %s = 0$." % (k, k)),
        ("Tích $(-n) \\cdot m$ lớn hơn tích $(-n) \\cdot (-m)$",
         "Sai vì $(-n) \\cdot m = -%s < %s = (-n) \\cdot (-m)$." % (k, k))
    ]
    list_vdc = [
        ("\\True Hiệu $(-n) \\cdot (-m) - n \\cdot (-m)$ bằng $%s$" % (2 * k),
         "Ta có $%s - (-%s) = %s + %s = %s$." % (k, k, k, k, 2 * k)),
        ("Tích $(-n) \\cdot (-m) \\cdot (-1)$ bằng $%s$" % k,
         "Sai vì $%s \\cdot (-1) = -%s$." % (k, k))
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
