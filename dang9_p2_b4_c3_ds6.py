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

def bt_dang9_p2_b4_c3_ds6(self):
    a = random.choice([6, 7, 8, 9])
    b = random.randint(55, 78)
    c = 101 - b
    # (-a)*b + a*(-c) - (-a) = (-a)*b + (-a)*c + a*1 = (-a)*(b + c - 1) = (-a)*100
    ans = -a * 100
    expr = "(-%s) \\cdot %s + %s \\cdot (-%s) - (-%s)" % (a, b, a, c, a)
    noidungcauhoi = "Cho biểu thức $S = %s$." % expr
    list_nb = [
        ("\\True Có thể viết $-(-%s) = %s \\cdot 1 = (-%s) \\cdot (-1)$" % (a, a, a),
         "Vì $-(-%s) = %s$, mà $%s \\cdot 1 = (-%s) \\cdot (-1) = %s$." % (a, a, a, a, a)),
        ("Tích thứ hai $%s \\cdot (-%s)$ có giá trị dương" % (a, c),
         "Sai vì $%s$ và $-%s$ khác dấu nên tích mang dấu âm." % (a, c))
    ]
    list_th = [
        ("\\True Đặt thừa số chung $-%s$, ta được $S = (-%s) \\cdot (%s + %s - 1)$" % (a, a, b, c),
         "Vì $%s \\cdot (-%s) = (-%s) \\cdot %s$ và $-(-%s) = (-%s) \\cdot (-1)$, nên $S = (-%s) \\cdot (%s + %s - 1)$." % (a, c, a, c, a, a, a, b, c)),
        ("Nếu đặt thừa số chung $%s$, ta được $S = %s \\cdot (-%s - %s - 1)$" % (a, a, b, c),
         "Sai vì $-(-%s) = +%s = %s \\cdot (+1)$, nên số hạng cuối trong ngoặc phải là $+1$." % (a, a, a))
    ]
    list_vd = [
        ("\\True Tổng trong ngoặc $(%s + %s - 1)$ bằng $100$" % (b, c),
         "Ta có $%s + %s - 1 = 101 - 1 = 100$." % (b, c)),
        ("Giá trị của biểu thức $S$ bằng $%s$" % (-ans),
         "Sai vì $S = (-%s) \\cdot 100 = %s$." % (a, ans))
    ]
    list_vdc = [
        ("\\True Giá trị của biểu thức $S$ bằng $%s$" % ans,
         "Ta có $S = (-%s) \\cdot 100 = %s$." % (a, ans)),
        ("Biểu thức $S$ lớn hơn $-%s$" % (a * 50),
         "Sai vì $S = %s < -%s$." % (ans, a * 50))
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
