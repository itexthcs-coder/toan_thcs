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

def bt_dang13_p2_b4_c3_ds6(self):
    a = random.randint(3, 9)
    b = random.randint(4, 15)
    u = random.choice([-8, -6, -5, -4, 4, 5, 6, 8])
    c = (-a) * u
    x_sol = b + u
    noidungcauhoi = "Xét bài toán tìm số nguyên $x$ thỏa mãn $(-%s) \\cdot (x - %s) = %s$." % (a, b, c)
    list_nb = [
        ("\\True Nếu $x = %s$ thì vế trái của đẳng thức bằng $0$" % b,
         "Khi $x = %s$ thì $x - %s = 0$, suy ra $(-%s) \\cdot 0 = 0$." % (b, b, a)),
        ("Vế phải luôn cùng dấu với thừa số $x - %s$" % b,
         "Sai vì $(-%s)$ là số âm, nên vế phải mang dấu ngược lại với dấu của $(x - %s)$." % (a, b))
    ]
    list_th = [
        ("\\True Giá trị của $(x - %s)$ bằng $%s$" % (b, u),
         "Vì $(-%s) \\cdot (%s) = %s$ nên $x - %s = %s$." % (a, u, c, b, u)),
        ("Giá trị của $(x - %s)$ bằng $%s$" % (b, -u),
         "Sai vì $(-%s) \\cdot (%s) = %s \\neq %s$." % (a, -u, -c, c))
    ]
    list_vd = [
        ("\\True Số nguyên $x$ thỏa mãn phương trình là $x = %s$" % x_sol,
         "Từ $x - %s = %s$, suy ra $x = %s + %s = %s$." % (b, u, u, b, x_sol)),
        ("Số nguyên $x$ thỏa mãn phương trình là $x = %s$" % (b - u),
         "Sai vì $x = %s + %s = %s$." % (b, u, x_sol))
    ]
    list_vdc = [
        ("\\True Tích $x \\cdot (-%s)$ có giá trị bằng $%s$" % (a, x_sol * (-a)),
         "Với $x = %s$, ta có $%s \\cdot (-%s) = %s$." % (x_sol, fmt_p(x_sol), a, x_sol * (-a))),
        ("Nếu thay vế phải thành $0$ thì phương trình vô nghiệm nguyên",
         "Sai vì khi $(-%s) \\cdot (x - %s) = 0$ thì $x - %s = 0 \\Rightarrow x = %s$." % (a, b, b, b))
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
