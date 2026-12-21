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

def bt_dang10_p2_b4_c3_ds6(self):
    a = random.choice([19, 23, 27, 31])
    b = random.randint(12, 26)
    c = random.randint(1, 9)
    k_num = 1000 + b - c
    ans = -a * 1000
    expr = "(-%s) \\cdot %s - %s \\cdot (-%s) + %s \\cdot (-%s)" % (a, k_num, a, b, a, c)
    noidungcauhoi = "Cho biểu thức $T = %s$." % expr
    list_nb = [
        ("\\True Biểu thức $-%s \\cdot (-%s)$ bằng $+%s \\cdot %s$" % (a, b, a, b),
         "Vì $(- %s) \\cdot (-%s) = +%s \\cdot %s$." % (a, b, a, b)),
        ("Biểu thức $+%s \\cdot (-%s)$ bằng $+%s \\cdot %s$" % (a, c, a, c),
         "Sai vì hai số nguyên khác dấu nhân nhau cho kết quả âm: $-%s \\cdot %s$." % (a, c))
    ]
    list_th = [
        ("\\True Đặt thừa số chung $-%s$, ta viết được $T = (-%s) \\cdot (%s - %s + %s)$" % (a, a, k_num, b, c),
         "Viết $T = (-%s) \\cdot %s + (-%s) \\cdot (-%s) + (-%s) \\cdot %s = (-%s) \\cdot (%s - %s + %s)$." % (a, k_num, a, b, a, c, a, k_num, b, c)),
        ("Khi đặt thừa số chung $-%s$, tổng trong ngoặc bằng $100$" % a,
         "Sai vì $%s - %s + %s = 1000$." % (k_num, b, c))
    ]
    list_vd = [
        ("\\True Giá trị trong ngoặc $(%s - %s + %s)$ bằng $1000$" % (k_num, b, c),
         "Ta có $%s - %s + %s = 1000$." % (k_num, b, c)),
        ("Giá trị của biểu thức $T$ bằng $%s$" % (-ans),
         "Sai vì $T = (-%s) \\cdot 1000 = %s$." % (a, ans))
    ]
    list_vdc = [
        ("\\True Giá trị của biểu thức $T$ bằng $%s$" % ans,
         "Ta có $T = (-%s) \\cdot 1000 = %s$." % (a, ans)),
        ("Số đối của $T$ là một số nguyên âm",
         "Sai vì $T = %s < 0$, nên số đối của $T$ là $%s > 0$." % (ans, -ans))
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
