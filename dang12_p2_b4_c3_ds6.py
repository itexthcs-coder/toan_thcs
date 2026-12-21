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

def bt_dang12_p2_b4_c3_ds6(self):
    a = random.randint(4, 9)
    b = random.randint(10, 22)
    c = random.randint(3, 12)
    p1 = (-a) * (-a)
    p2 = (-a) * b
    p3 = a * (-c)
    ans = p1 + p2 - p3
    expr = "(-%s) \\cdot (-%s) + (-%s) \\cdot %s - %s \\cdot (-%s)" % (a, a, a, b, a, c)
    noidungcauhoi = "Cho biểu thức $B = %s$." % expr
    list_nb = [
        ("\\True Tích đầu tiên $(-%s) \\cdot (-%s)$ bằng $%s$" % (a, a, p1),
         "Nhân hai số nguyên âm: $(-%s) \\cdot (-%s) = %s \\cdot %s = %s$." % (a, a, a, a, p1)),
        ("Tích thứ hai $(-%s) \\cdot %s$ bằng $+%s$" % (a, b, -p2),
         "Sai vì hai số nguyên khác dấu nhân nhau cho kết quả âm: $%s$." % p2)
    ]
    list_th = [
        ("\\True Có thể viết $-%s \\cdot (-%s) = +%s \\cdot %s$" % (a, c, a, c),
         "Vì $%s \\cdot (-%s) = -%s$, nên $-%s \\cdot (-%s) = -(-%s) = +%s = +%s \\cdot %s$." % (a, c, a * c, a, c, a * c, a * c, a, c)),
        ("Giá trị của $B$ luôn bằng $%s$" % (p1 + p2 + p3),
         "Sai vì $-%s \\cdot (-%s) = +%s$, nên $B = %s$." % (a, c, a * c, ans))
    ]
    list_vd = [
        ("\\True Đặt thừa số chung $%s$, ta viết được $B = %s \\cdot (%s - %s + %s)$" % (a, a, a, b, c),
         "Viết $B = %s \\cdot %s - %s \\cdot %s + %s \\cdot %s = %s \\cdot (%s - %s + %s)$." % (a, a, a, b, a, c, a, a, b, c)),
        ("Đặt thừa số chung $%s$, ta viết được $B = %s \\cdot (-%s - %s + %s)$" % (a, a, a, b, c),
         "Sai vì $(-%s) \\cdot (-%s) = +%s \\cdot %s$, số hạng đầu trong ngoặc là $+%s$." % (a, a, a, a, a))
    ]
    list_vdc = [
        ("\\True Giá trị của biểu thức $B$ bằng $%s$" % ans,
         "Ta có $B = %s \\cdot (%s) = %s$." % (a, a - b + c, ans)),
        ("Số $B$ không chia hết cho $%s$" % a,
         "Sai vì $B = %s \\cdot (%s)$ luôn chia hết cho $%s$." % (a, a - b + c, a))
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
