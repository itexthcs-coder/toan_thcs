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

def bt_dang14_p2_b4_c3_ds6(self):
    a = random.randint(3, 12)
    b = random.randint(4, 15)
    while a == b:
        b = random.randint(4, 15)
    x1 = -a
    x2 = b
    s_sol = x1 + x2
    p_sol = x1 * x2
    noidungcauhoi = "Cho phương trình tích $(x + %s) \\cdot (x - %s) = 0$ với $x \\in \\mathbb{Z}$." % (a, b)
    list_nb = [
        ("\\True Một tích hai số nguyên bằng $0$ khi và chỉ khi có ít nhất một thừa số bằng $0$",
         "Đây là tính chất cơ bản của phép nhân với số $0$: $A \\cdot B = 0$ khi $A = 0$ hoặc $B = 0$."),
        ("Phương trình trên chỉ có duy nhất một giá trị nguyên $x$ thỏa mãn",
         "Sai vì có hai giá trị thỏa mãn là $x = -%s$ và $x = %s$." % (a, b))
    ]
    list_th = [
        ("\\True Giá trị $x = %s$ là một nghiệm nguyên của phương trình" % x1,
         "Thay $x = %s$: $(%s + %s) \\cdot (%s - %s) = 0 \\cdot (%s) = 0$." % (x1, x1, a, x1, b, x1 - b)),
        ("Giá trị $x = %s$ là một nghiệm của phương trình" % (-b),
         "Sai vì thay $x = %s$ cho $(%s) \\cdot (%s) \\neq 0$." % (-b, -b + a, -2 * b))
    ]
    list_vd = [
        ("\\True Tổng tất cả các số nguyên $x$ thỏa mãn phương trình bằng $%s$" % s_sol,
         "Hai nghiệm là $x = -%s$ và $x = %s$, nên tổng là $(-%s) + %s = %s$." % (a, b, a, b, s_sol)),
        ("Tổng tất cả các số nguyên $x$ thỏa mãn phương trình bằng $%s$" % (a + b),
         "Sai vì hai nghiệm là $-%s$ và $%s$ có tổng bằng $%s$." % (a, b, s_sol))
    ]
    list_vdc = [
        ("\\True Tích của hai nghiệm nguyên đó là một số nguyên âm bằng $%s$" % p_sol,
         "Ta có $(-%s) \\cdot %s = %s < 0$." % (a, b, p_sol)),
        ("Với $x = 0$, vế trái của phương trình có giá trị bằng $%s$" % (a * b),
         "Sai vì khi $x = 0$ thì $(0 + %s) \\cdot (0 - %s) = %s \\cdot (-%s) = -%s$." % (a, b, a, b, a * b))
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
