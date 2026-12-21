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

def bt_dang12_p2_b5_c3_ds6(self):
    a_c = random.choice([3, 4, 5])
    a = 5 * a_c
    b = random.choice([-4, -3, -2, 2, 3])
    # A = 5*a*b - 3*(a + b) (BT 3.46) -> for random values
    val_a = 5 * a * b - 3 * (a + b)
    noidungcauhoi = "Cho biểu thức $A = 5ab - 3(a + b)$ với $a = %s$ và $b = %s$." % (a, b)
    list_nb = [
        ("\\True Giá trị của tích $5ab$ bằng $%s$" % (5 * a * b),
         "Thay $a = %s, b = %s$: $5ab = 5 \\cdot %s \\cdot (%s) = %s$." % (a, b, a, b, 5 * a * b)),
        ("Tổng $a + b$ bằng $%s$" % (a - b),
         "Sai vì $a + b = %s + (%s) = %s$." % (a, b, a + b))
    ]
    list_th = [
        ("\\True Giá trị của biểu thức $-3(a + b)$ bằng $%s$" % (-3 * (a + b)),
         "Ta có $-3 \\cdot (%s) = %s$." % (a + b, -3 * (a + b))),
        ("Giá trị của biểu thức $A$ bằng $%s$" % (5 * a * b + 3 * (a + b)),
         "Sai vì $A = %s - %s = %s$." % (5 * a * b, 3 * (a + b), val_a))
    ]
    list_vd = [
        ("\\True Giá trị của biểu thức $A$ bằng $%s$" % val_a,
         "Ta có $A = %s - 3 \\cdot (%s) = %s$." % (5 * a * b, a + b, val_a)),
        ("Giá trị của biểu thức $A$ là một số chia hết cho $10$" if val_a % 10 != 0 else "Giá trị của biểu thức $A$ không chia hết cho $3$",
         "Sai vì $A = %s$ (kiểm tra tính chia hết cho $10$ hoặc $3$)." % val_a)
    ]
    div_test = 3 if val_a % 3 == 0 else 5
    if val_a % 3 == 0:
        d_t = ("\\True Giá trị của $A$ là một bội của $3$", "Vì $%s \\;\\vdots\\; 3$ nên $A$ là bội của $3$." % val_a)
        d_f = ("Giá trị của $A$ không chia hết cho $3$", "Sai vì $%s = 3 \\cdot (%s)$ chia hết cho $3$." % (val_a, val_a // 3))
    else:
        d_t = ("\\True Nếu thay $a = 4, b = -3$ vào $A$, ta được giá trị mới là $-63$",
               "Với $a = 4, b = -3$: $A = 5 \\cdot 4 \\cdot (-3) - 3 \\cdot (4 - 3) = -60 - 3 = -63$.")
        d_f = ("Với $a = 4, b = -3$ thì $A = 63$", "Sai vì $A = -63$.")
    list_vdc = [d_t, d_f]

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
