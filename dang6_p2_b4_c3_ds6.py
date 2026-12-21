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

def bt_dang6_p2_b4_c3_ds6(self):
    a = -random.choice([3, 4, 5, 6, 7])
    b = random.randint(12, 24)
    c = -random.randint(3, 9)
    val_sum = a * (b + c)
    val_diff = a * (b - c)
    noidungcauhoi = "Cho ba số nguyên $a = %s$, $b = %s$ và $c = %s$." % (a, b, c)
    list_nb = [
        ("\\True Giá trị của biểu thức $a \\cdot (b + c)$ bằng giá trị của biểu thức $a \\cdot b + a \\cdot c$",
         "Theo tính chất phân phối của phép nhân đối với phép cộng: $a \\cdot (b + c) = a \\cdot b + a \\cdot c$."),
        ("Theo tính chất phân phối, $a \\cdot (b - c) = a \\cdot b - c$",
         "Sai vì thiếu thừa số $a$ ở số hạng thứ hai: phải là $a \\cdot b - a \\cdot c$.")
    ]
    list_th = [
        ("\\True Giá trị của $a \\cdot b + a \\cdot c$ bằng $%s$" % val_sum,
         "Ta có $b + c = %s + (%s) = %s$, nên $a \\cdot (b + c) = (%s) \\cdot %s = %s$." % (b, c, b + c, a, b + c, val_sum)),
        ("Giá trị của $a \\cdot b + a \\cdot c$ bằng $%s$" % (-val_sum),
         "Sai vì tính đúng cho kết quả $%s$." % val_sum)
    ]
    list_vd = [
        ("\\True Giá trị của biểu thức $a \\cdot (b - c)$ bằng $%s$" % val_diff,
         "Ta có $b - c = %s - (%s) = %s$, suy ra $a \\cdot (b - c) = (%s) \\cdot %s = %s$." % (b, c, b - c, a, b - c, val_diff)),
        ("Tích $a \\cdot c$ là một số nguyên âm",
         "Sai vì $a = %s < 0$ và $c = %s < 0$ cùng dấu nên $a \\cdot c = %s > 0$." % (a, c, a * c))
    ]
    list_vdc = [
        ("\\True Hiệu $a \\cdot b - a \\cdot c$ bằng $%s$" % val_diff,
         "Theo tính chất phân phối đối với phép trừ: $a \\cdot b - a \\cdot c = a \\cdot (b - c) = %s$." % val_diff),
        ("Giá trị của $a \\cdot b + a \\cdot c$ lớn hơn $0$",
         "Sai vì $a \\cdot b + a \\cdot c = %s < 0$." % val_sum)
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
