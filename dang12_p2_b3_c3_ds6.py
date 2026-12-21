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

def bt_dang12_p2_b3_c3_ds6(self):
    a = random.randint(25, 55)
    b = random.randint(28, 52)
    c = random.randint(6, 18)
    x1 = random.randint(8, 22)
    y1 = random.randint(5, 19)
    const_abc = a - b + c
    r1 = a - x1 - (b + y1 - c)
    r2 = a - (-x1) - (b + y1 - c)
    expr = "%s - x - (%s + y - %s)" % (a, b, c)
    noidungcauhoi = "Cho biểu thức $R = %s$ với $x, y \\in \\mathbb{Z}$." % expr
    list_nb = [
        ("\\True Khi bỏ dấu ngoặc, ta được $R = %s - x - %s - y + %s$" % (a, b, c),
         "Đổi dấu tất cả các số hạng trong ngoặc $(%s + y - %s)$ vì có dấu $-$ đứng trước." % (b, c)),
        ("Khi bỏ dấu ngoặc, ta được $R = %s - x - %s + y - %s$" % (a, b, c),
         "Sai vì đổi sai dấu của $+y$ và $-%s$." % c)
    ]
    list_th = [
        ("\\True Sau khi thu gọn phần số, ta viết được $R = (%s) - x - y$" % const_abc,
         "Nhóm các hằng số: $(%s - %s + %s) - x - y = (%s) - x - y$." % (a, b, c, const_abc)),
        ("Tổng phần số của $R$ bằng $%s$" % (a - b - c),
         "Sai vì phần số là $%s - %s + %s = %s$." % (a, b, c, const_abc))
    ]
    list_vd = [
        ("\\True Khi $x = %s$ và $y = %s$, giá trị của $R$ bằng $%s$" % (x1, y1, r1),
         "Thay vào dạng rút gọn: $R = (%s) - %s - %s = %s$." % (const_abc, x1, y1, r1)),
        ("Khi $x = %s$ và $y = %s$, giá trị của $R$ bằng $%s$" % (x1, y1, r1 + 2 * y1),
         "Sai vì phải trừ cả $x$ và $y$, nên $R = %s$." % r1)
    ]
    list_vdc = [
        ("\\True Nếu đổi dấu $x$ thành $x = -%s$ và giữ nguyên $y = %s$ thì $R = %s$" % (x1, y1, r2),
         "Ta có $R = (%s) - (-%s) - %s = (%s) + %s - %s = %s$." % (const_abc, x1, y1, const_abc, x1, y1, r2)),
        ("Khi $x$ và $y$ cùng là hai số đối nhau thì $R$ phụ thuộc vào giá trị của $x$",
         "Sai vì khi $y = -x$, ta có $-x - y = -x - (-x) = 0$, nên $R = %s$ không đổi." % const_abc)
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
