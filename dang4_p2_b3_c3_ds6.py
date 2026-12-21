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

def bt_dang4_p2_b3_c3_ds6(self):
    a = random.randint(45, 95)
    b = random.randint(15, 38)
    c = random.randint(20, 50)
    d = random.randint(12, 35)
    e = random.randint(8, 25)
    v1 = a - b
    v2 = c - d + e
    ans = v1 - v2
    expr = "(%s - %s) - (%s - %s + %s)" % (a, b, c, d, e)
    noidungcauhoi = "Cho biểu thức $A = %s$." % expr
    list_nb = [
        ("\\True Bỏ dấu ngoặc biểu thức $A$, ta được $%s - %s - %s + %s - %s$" % (a, b, c, d, e),
         "Ngoặc thứ nhất có dấu $+$ nên giữ nguyên dấu; ngoặc thứ hai có dấu $-$ nên đổi dấu tất cả các số hạng bên trong: $A = %s - %s - %s + %s - %s$." % (a, b, c, d, e)),
        ("Bỏ dấu ngoặc biểu thức $A$, ta được $%s - %s - %s - %s + %s$" % (a, b, c, d, e),
         "Sai vì đã đổi sai dấu hai số hạng cuối $-%s$ và $+%s$." % (d, e))
    ]
    list_th = [
        ("\\True Giá trị của biểu thức trong ngoặc thứ hai $(%s - %s + %s)$ bằng $%s$" % (c, d, e, v2),
         "Ta có $%s - %s + %s = %s$." % (c, d, e, v2)),
        ("Khi thực hiện trong ngoặc trước, ta có $A = %s - %s$" % (a + b, v2),
         "Sai vì ngoặc thứ nhất là $%s - %s = %s$, không phải $%s$." % (a, b, v1, a + b))
    ]
    list_vd = [
        ("\\True Giá trị của biểu thức $A$ bằng $%s$" % ans,
         "Ta có $A = %s - %s = %s$." % (v1, fmt_p(v2), ans)),
        ("Giá trị của biểu thức $A$ bằng $%s$" % (v1 - (c - d - e)),
         "Sai vì phép tính đúng cho $A = %s$." % ans)
    ]
    sign_true = ("\\True $A$ là một số nguyên dương" if ans > 0 else ("\\True $A$ là một số nguyên âm" if ans < 0 else "\\True $A$ bằng $0$"))
    sign_false = ("$A$ là một số nguyên âm" if ans > 0 else "$A$ là một số nguyên dương")
    list_vdc = [
        (sign_true, "Vì $A = %s$ nên khẳng định này đúng." % ans),
        (sign_false, "Sai vì $A = %s$." % ans)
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
