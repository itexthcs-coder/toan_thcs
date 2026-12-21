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

def bt_dang6_p2_b3_c3_ds6(self):
    a = random.randint(150, 320)
    b = random.randint(80, 180)
    c = random.randint(25, 75)
    d = random.randint(15, 65)
    inner = c + d
    brack = b - inner
    ans = a - brack
    expr = "%s - [%s - (%s + %s)]" % (a, b, c, d)
    noidungcauhoi = "Cho biểu thức $K = %s$." % expr
    list_nb = [
        ("\\True Khi bỏ dấu ngoặc tròn bên trong ngoặc vuông, ta được $K = %s - [%s - %s - %s]$" % (a, b, c, d),
         "Vì trước ngoặc tròn $(%s + %s)$ là dấu $-$ nên đổi dấu thành $-%s - %s$." % (c, d, c, d)),
        ("Khi bỏ dấu ngoặc tròn bên trong ngoặc vuông, ta được $K = %s - [%s - %s + %s]$" % (a, b, c, d),
         "Sai vì chưa đổi dấu số hạng $+%s$ thành $-%s$." % (d, d))
    ]
    list_th = [
        ("\\True Khi bỏ tiếp dấu ngoặc vuông, ta được $K = %s - %s + %s + %s$" % (a, b, c, d),
         "Từ $K = %s - [%s - %s - %s]$, bỏ ngoặc vuông có dấu $-$ phía trước ta được $%s - %s + %s + %s$." % (a, b, c, d, a, b, c, d)),
        ("Khi bỏ toàn bộ các dấu ngoặc, ta được $K = %s - %s - %s - %s$" % (a, b, c, d),
         "Sai vì $-(%s - %s - %s) = -%s + %s + %s$." % (b, c, d, b, c, d))
    ]
    list_vd = [
        ("\\True Giá trị trong dấu ngoặc vuông $[%s - (%s + %s)]$ bằng $%s$" % (b, c, d, brack),
         "Ta có $%s - (%s + %s) = %s - %s = %s$." % (b, c, d, b, inner, brack)),
        ("Giá trị trong dấu ngoặc vuông bằng $%s$" % (b + c + d),
         "Sai vì giá trị trong ngoặc vuông là $%s - %s = %s$." % (b, inner, brack))
    ]
    list_vdc = [
        ("\\True Giá trị cuối cùng của $K$ bằng $%s$" % ans,
         "Ta có $K = %s - (%s) = %s$." % (a, brack, ans)),
        ("Giá trị cuối cùng của $K$ bằng $%s$" % (a - b - c - d),
         "Sai vì $K = %s - %s + %s + %s = %s$." % (a, b, c, d, ans))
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
