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

def bt_dang13_p2_b3_c3_ds6(self):
    a = random.randint(25, 65)
    b = random.randint(10, 35)
    c = random.randint(15, 50)
    d = random.randint(8, 30)
    while c == d:
        d = random.randint(8, 30)
    rhs = -c + d
    # a - (x - b) = rhs => a - x + b = rhs => (a + b) - x = rhs => x = (a + b) - rhs
    x_sol = (a + b) - rhs
    noidungcauhoi = "Xét bài toán tìm số nguyên $x$ thỏa mãn $%s - (x - %s) = (-%s) + %s$." % (a, b, c, d)
    list_nb = [
        ("\\True Bỏ dấu ngoặc ở vế trái, ta được $%s - x + %s$" % (a, b),
         "Trước ngoặc $(x - %s)$ là dấu $-$ nên đổi dấu thành $-x + %s$." % (b, b)),
        ("Bỏ dấu ngoặc ở vế trái, ta được $%s - x - %s$" % (a, b),
         "Sai vì $-%s$ khi đổi dấu phải thành $+%s$." % (b, b))
    ]
    list_th = [
        ("\\True Giá trị ở vế phải bằng $%s$" % rhs,
         "Ta có $(-%s) + %s = %s$." % (c, d, rhs)),
        ("Sau khi thu gọn vế trái, phương trình trở thành $%s - x = %s$" % (a - b, rhs),
         "Sai vì $%s + %s = %s$, nên vế trái là $%s - x$." % (a, b, a + b, a + b))
    ]
    list_vd = [
        ("\\True Số nguyên $x$ tìm được là $%s$" % x_sol,
         "Ta có $(%s + %s) - x = %s \\Rightarrow %s - x = %s \\Rightarrow x = %s - (%s) = %s$." % (a, b, rhs, a + b, rhs, a + b, rhs, x_sol)),
        ("Số nguyên $x$ tìm được là $%s$" % ((a - b) - rhs),
         "Sai vì nghiệm đúng là $x = %s$." % x_sol)
    ]
    list_vdc = [
        ("\\True Số nguyên $x$ thỏa mãn lớn hơn $%s$" % (x_sol - 5),
         "Vì $x = %s > %s$ nên khẳng định đúng." % (x_sol, x_sol - 5)),
        ("Giá trị $x - (%s)$ là số âm" % (x_sol - 2),
         "Sai vì $x - (%s) = %s - (%s) = 2 > 0$." % (x_sol - 2, x_sol, x_sol - 2))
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
