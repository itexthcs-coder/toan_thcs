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

def bt_dang11_p2_b3_c3_ds6(self):
    a = random.randint(150, 320)
    b = random.randint(45, 95)
    x1 = random.randint(15, 45)
    x2 = -(a + b) + random.choice([-12, -8, 12, 18])
    q_x1 = (-a) - (b + x1)
    q_x2 = (-a) - (b + x2)
    x_zero = -a - b
    noidungcauhoi = "Cho biểu thức $Q = (-%s) - (%s + x)$ với $x \\in \\mathbb{Z}$." % (a, b)
    list_nb = [
        ("\\True Khi bỏ dấu ngoặc, ta viết được $Q = -%s - %s - x$" % (a, b),
         "Trước ngoặc $(%s + x)$ là dấu $-$ nên $Q = -%s - %s - x$." % (b, a, b)),
        ("Khi bỏ dấu ngoặc, ta viết được $Q = -%s - %s + x$" % (a, b),
         "Sai vì $+x$ bên trong ngoặc có dấu $-$ phía trước phải đổi thành $-x$.")
    ]
    list_th = [
        ("\\True Tại $x = %s$, giá trị của $Q$ bằng $%s$" % (x1, q_x1),
         "Thay $x = %s$, ta có $Q = (-%s) - (%s + %s) = -%s - %s = %s$." % (x1, a, b, x1, a, b + x1, q_x1)),
        ("Tại $x = %s$, giá trị của $Q$ bằng $%s$" % (x1, -a - b + x1),
         "Sai vì $Q = %s$." % q_x1)
    ]
    list_vd = [
        ("\\True Tại $x = %s$, giá trị của $Q$ bằng $%s$" % (x2, q_x2),
         "Với $x = %s$, $Q = (-%s) - (%s) = -%s - %s = %s$." % (x2, a, b + x2, a + b, x2, q_x2)),
        ("Với mọi số nguyên âm $x$, giá trị của $Q$ luôn âm",
         "Sai vì chẳng hạn khi $x = %s$, ta được $Q = %s$ (hoặc với $x = %s$ đủ nhỏ âm thì $Q > 0$)." % (x_zero - 5, 5, x_zero - 5))
    ]
    list_vdc = [
        ("\\True Với $x = %s$ thì biểu thức $Q$ có giá trị bằng $0$" % x_zero,
         "Ta có $Q = -%s - (%s) = %s - (%s) = 0$." % (a + b, x_zero, -a - b, x_zero)),
        ("Không có số nguyên $x$ nào để $Q = 0$",
         "Sai vì tại $x = %s$ thì $Q = 0$." % x_zero)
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
