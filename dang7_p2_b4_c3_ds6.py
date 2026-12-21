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

def bt_dang7_p2_b4_c3_ds6(self):
    a = random.choice([4, 5, 6, 7, 8])
    k = random.randint(1100, 2900)
    m = random.randint(120, 380)
    ans = a * m
    expr = "%s \\cdot (%s + %s) + %s \\cdot (-%s)" % (a, m, k, a, k)
    noidungcauhoi = "Cho biểu thức $M = %s$." % expr
    list_nb = [
        ("\\True Đặt thừa số chung $%s$, ta viết được $M = %s \\cdot [(%s + %s) + (-%s)]$" % (a, a, m, k, k),
         "Áp dụng tính chất phân phối $a \\cdot b + a \\cdot c = a \\cdot (b + c)$ với thừa số chung $a = %s$." % a),
        ("Khi đặt thừa số chung $%s$, biểu thức trong ngoặc là $(%s + %s + %s)$" % (a, m, k, k),
         "Sai vì số hạng thứ hai là $-%s$ chứ không phải $+%s$." % (k, k))
    ]
    list_th = [
        ("\\True Tổng trong dấu ngoặc vuông $[(%s + %s) + (-%s)]$ bằng $%s$" % (m, k, k, m),
         "Ta có $(%s + %s) + (-%s) = %s + [%s + (-%s)] = %s + 0 = %s$." % (m, k, k, m, k, k, m, m)),
        ("Phần tích $%s \\cdot (-%s)$ có giá trị dương" % (a, k),
         "Sai vì $%s$ và $-%s$ khác dấu nên tích của chúng mang dấu âm ($-%s$)." % (a, k, a * k))
    ]
    list_vd = [
        ("\\True Giá trị của biểu thức $M$ bằng $%s$" % ans,
         "Ta có $M = %s \\cdot %s = %s$." % (a, m, ans)),
        ("Giá trị của biểu thức $M$ bằng $%s$" % (a * (m + 2 * k)),
         "Sai vì $M = %s \\cdot %s = %s$." % (a, m, ans))
    ]
    list_vdc = [
        ("\\True Giá trị của $M$ nhỏ hơn $%s \\cdot %s$" % (a, k),
         "Vì $M = %s \\cdot %s$ và $%s < %s$ nên $M = %s < %s$." % (a, m, m, k, ans, a * k)),
        ("Tổng $M + %s \\cdot (-%s)$ bằng $0$" % (a, m + 5),
         "Sai vì $M + %s \\cdot (-%s) = %s \\cdot (%s - %s) = %s \\neq 0$." % (a, m + 5, a, m, m + 5, -5 * a))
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
