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

def bt_dang9_p2_b3_c3_ds6(self):
    k = random.randint(1500, 3500)
    d1 = random.randint(2, 6)
    m = random.randint(210, 480)
    d2 = random.randint(7, 15)
    a, b, c, d = k + d1, m + d2, k, m
    ans = d1 + d2
    expr = "%s + %s - %s - %s" % (a, b, c, d)
    noidungcauhoi = "Cho biểu thức $E = %s$." % expr
    list_nb = [
        ("\\True Đổi vị trí các số hạng kèm theo dấu và nhóm cặp, ta được $E = (%s - %s) + (%s - %s)$" % (a, c, b, d),
         "Đổi vị trí $-%s$ kèm theo dấu $-$ lên gần $%s$ rồi đặt ngoặc: $E = (%s - %s) + (%s - %s)$." % (c, a, a, c, b, d)),
        ("Nếu đặt dấu ngoặc có dấu $-$ đằng trước cho hai số cuối, ta được $E = %s + %s - (%s - %s)$" % (a, b, c, d),
         "Sai vì đặt dấu $-$ trước ngoặc phải đổi dấu $-%s$ thành $+%s$, tức là $-(%s + %s)$." % (d, d, c, d))
    ]
    list_th = [
        ("\\True Kết quả của nhóm thứ nhất $(%s - %s)$ bằng $%s$" % (a, c, d1),
         "Ta có $%s - %s = %s$." % (a, c, d1)),
        ("Kết quả của nhóm thứ hai $(%s - %s)$ bằng $-%s$" % (b, d, d2),
         "Sai vì $%s - %s = +%s$." % (b, d, d2))
    ]
    list_vd = [
        ("\\True Giá trị của biểu thức $E$ bằng $%s$" % ans,
         "Ta có $E = %s + %s = %s$." % (d1, d2, ans)),
        ("Giá trị của biểu thức $E$ bằng $%s$" % (d1 - d2),
         "Sai vì $E = %s + %s = %s$." % (d1, d2, ans))
    ]
    list_vdc = [
        ("\\True Biểu thức $E - %s$ có giá trị bằng $%s$" % (d1, d2),
         "Ta có $E - %s = %s - %s = %s$." % (d1, ans, d1, d2)),
        ("Hiệu hai nhóm $(%s - %s) - (%s - %s)$ có kết quả dương" % (a, c, b, d),
         "Sai vì $%s - %s = %s < 0$." % (d1, d2, d1 - d2))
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
