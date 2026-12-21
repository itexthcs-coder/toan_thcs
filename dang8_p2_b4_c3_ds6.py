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

def bt_dang8_p2_b4_c3_ds6(self):
    a = random.choice([3, 4, 5, 6, 7])
    b = random.randint(15, 42)
    c = random.randint(110, 180)
    ans = a * c
    expr = "(-%s) \\cdot (-%s) + %s \\cdot (%s - %s)" % (a, b, a, c, b)
    noidungcauhoi = "Cho biểu thức $N = %s$." % expr
    list_nb = [
        ("\\True Tích $(- %s) \\cdot (- %s)$ có giá trị bằng $%s \\cdot %s$" % (a, b, a, b),
         "Áp dụng quy tắc nhân hai số nguyên âm: $(-%s) \\cdot (-%s) = %s \\cdot %s$." % (a, b, a, b)),
        ("Tích $(- %s) \\cdot (- %s)$ bằng $-%s$" % (a, b, a * b),
         "Sai vì hai số nguyên âm nhân nhau cho kết quả dương ($%s$)." % (a * b))
    ]
    list_th = [
        ("\\True Có thể viết lại $N = %s \\cdot (%s + %s - %s)$" % (a, b, c, b),
         "Thay $(-%s) \\cdot (-%s) = %s \\cdot %s$ rồi đặt nhân tử chung $%s$: $N = %s \\cdot (%s + %s - %s)$." % (a, b, a, b, a, a, b, c, b)),
        ("Nếu đặt $-%s$ làm thừa số chung thì trong ngoặc là $(-%s + %s - %s)$" % (a, b, c, b),
         "Sai vì khi đặt $-%s$ ra ngoài, phần cộng $%s \\cdot (%s - %s)$ phải đổi thành $-%s \\cdot [-(%s - %s)]$." % (a, a, c, b, a, c, b))
    ]
    list_vd = [
        ("\\True Giá trị của biểu thức $N$ bằng $%s$" % ans,
         "Ta có $N = %s \\cdot %s = %s$." % (a, c, ans)),
        ("Giá trị của biểu thức $N$ phụ thuộc vào số $%s$" % b,
         "Sai vì $%s - %s = 0$ nên kết quả chỉ là $%s \\cdot %s = %s$." % (b, b, a, c, ans))
    ]
    list_vdc = [
        ("\\True Nếu đổi dấu số $%s$ đầu tiên thành $+%s$ thì kết quả mới là $%s$" % (a, a, a * (c - 2 * b)),
         "Khi đó $N' = %s \\cdot (-%s) + %s \\cdot (%s - %s) = %s \\cdot (%s - %s) = %s$." % (a, b, a, c, b, a, c, 2 * b, a * (c - 2 * b))),
        ("Hiệu $N - %s \\cdot %s$ là số nguyên âm" % (a, c - 10),
         "Sai vì $N - %s \\cdot %s = %s \\cdot 10 = %s > 0$." % (a, c - 10, a, 10 * a))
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
