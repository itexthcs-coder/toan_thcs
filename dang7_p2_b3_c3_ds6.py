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

def bt_dang7_p2_b3_c3_ds6(self):
    a = random.randint(15, 55)
    b = random.randint(40, 95)
    c = random.randint(12, 48)
    while a == c:
        c = random.randint(12, 48)
    ans = a - c
    expr = "[%s + (-%s)] - [-%s - (-%s)]" % (a, b, b, c)
    noidungcauhoi = "Cho biểu thức $B = %s$." % expr
    list_nb = [
        ("\\True Viết phần trong ngoặc vuông thứ nhất không có ngoặc tròn, ta được $%s - %s$" % (a, b),
         "Theo quy tắc bỏ ngoặc đơn giản: $%s + (-%s) = %s - %s$." % (a, b, a, b)),
        ("Biểu thức trong ngoặc vuông thứ hai bằng $-%s - %s$" % (b, c),
         "Sai vì $-%s - (-%s) = -%s + %s$." % (b, c, b, c))
    ]
    list_th = [
        ("\\True Khi bỏ cả hai dấu ngoặc vuông, ta được $B = %s - %s + %s - %s$" % (a, b, b, c),
         "Ta có $B = (%s - %s) - (-%s + %s) = %s - %s + %s - %s$." % (a, b, b, c, a, b, b, c)),
        ("Khi bỏ cả hai dấu ngoặc vuông, ta được $B = %s - %s - %s + %s$" % (a, b, b, c),
         "Sai vì chưa đổi dấu các số hạng trong ngoặc vuông thứ hai.")
    ]
    list_vd = [
        ("\\True Cặp số đối $(-%s + %s)$ trong biểu thức triệt tiêu nhau cho tổng bằng $0$" % (b, b),
         "Nhóm hai số đối nhau: $(-%s) + %s = 0$." % (b, b)),
        ("Giá trị của $B$ phụ thuộc vào số $%s$" % b,
         "Sai vì $-%s + %s = 0$ nên $B = %s - %s$ không còn chứa $%s$." % (b, b, a, c, b))
    ]
    list_vdc = [
        ("\\True Kết quả của biểu thức $B$ bằng $%s$" % ans,
         "Ta có $B = %s + (-%s + %s) - %s = %s + 0 - %s = %s$." % (a, b, b, c, a, c, ans)),
        ("Kết quả của biểu thức $B$ bằng $%s$" % (a - 2 * b - c),
         "Sai vì $B = %s - %s = %s$." % (a, c, ans))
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
