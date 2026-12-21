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

def bt_dang14_p2_b5_c3_ds6(self):
    u = random.choice([-6, -5, -4, -3, 3, 4, 5, 6])
    q = random.choice([-7, -5, -4, 4, 5, 7])
    a_abs = abs(u * q)
    # (-a_abs) : (x - b) = q => x - b = (-a_abs) / q
    diff_xb = (-a_abs) // q
    b = random.randint(3, 12)
    x_sol = b + diff_xb
    c = random.randint(5, 18)
    d = q + c
    noidungcauhoi = "Xét phương trình tìm số nguyên $x$: $(-%s) : (x - %s) + %s = %s$." % (a_abs, b, c, d)
    list_nb = [
        ("\\True Giá trị của phép chia $(-%s) : (x - %s)$ bằng $%s$" % (a_abs, b, q),
         "Ta có $(-%s) : (x - %s) = %s - %s = %s$." % (a_abs, b, d, c, q)),
        ("Giá trị của phép chia $(-%s) : (x - %s)$ bằng $%s$" % (a_abs, b, d + c),
         "Sai vì phải chuyển $+%s$ sang trừ đi: %s - %s = %s." % (c, d, c, q))
    ]
    list_th = [
        ("\\True Giá trị của $(x - %s)$ bằng $%s$" % (b, diff_xb),
         "Từ $(-%s) : (x - %s) = %s$, suy ra $x - %s = (-%s) : %s = %s$." % (a_abs, b, q, b, a_abs, fmt_p(q), diff_xb)),
        ("Giá trị của $(x - %s)$ bằng $%s$" % (b, -diff_xb),
         "Sai vì dấu của thương sai quy tắc.")
    ]
    list_vd = [
        ("\\True Số nguyên $x$ thỏa mãn phương trình là $x = %s$" % x_sol,
         "Từ $x - %s = %s$, suy ra $x = %s + %s = %s$." % (b, diff_xb, diff_xb, b, x_sol)),
        ("Số nguyên $x$ thỏa mãn phương trình là $x = %s$" % (b - diff_xb),
         "Sai vì $x = %s + %s = %s$." % (diff_xb, b, x_sol))
    ]
    list_vdc = [
        ("\\True Hiệu $(x - %s)$ là một ước của $-%s$" % (b, a_abs),
         "Vì $(-%s) \\;\\vdots\\; (x - %s)$ với thương $%s$ nên $x - %s = %s$ là ước của $-%s$." % (a_abs, b, q, b, diff_xb, a_abs)),
        ("Giá trị $x$ tìm được bằng $%s$" % b,
         "Sai vì nếu $x = %s$ thì số chia $x - %s = 0$ (không có phép chia cho $0$)." % (b, b))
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
