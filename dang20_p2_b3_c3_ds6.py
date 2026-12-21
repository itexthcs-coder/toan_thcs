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

def bt_dang20_p2_b3_c3_ds6(self):
    f0 = random.choice([-2, -1, 1, 2])
    a = random.randint(6, 12)
    b = random.randint(2, 5)
    c = random.randint(3, 8)
    d = random.randint(4, 10)
    f_mid = f0 - (a - b)
    f_end = f_mid + (-c + d)

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt, ->] (0,-1.8)--(0,2.2) node[above] {Tầng};\n"
        "\\draw[line width=1pt, dashed] (-1.5,0)--(1.5,0);\n"
        "\\fill (0,0) circle (1pt) node[right] {Mặt đất ($0$)};\n"
        "\\fill (0,1.4) circle (1pt) node[left] {Các tầng nổi ($+$)};\n"
        "\\fill (0,-1.2) circle (1pt) node[left] {Các tầng hầm ($-$)};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )
    expr = "%s - (%s - %s) + (-%s + %s)" % (fmt_p(f0), a, b, c, d)
    noidungcauhoi = (
        "Trong một tòa nhà có các tầng nổi (số dương) và tầng hầm (số âm), một thang máy bắt đầu tại tầng $%s$ và kết thúc hành trình ở tầng được tính bằng biểu thức $H = %s$.\n"
        % (f0, expr) + tikz
    )
    list_nb = [
        ("\\True Bỏ tất cả dấu ngoặc, biểu thức trở thành $H = %s - %s + %s - %s + %s$" % (f0, a, b, c, d),
         "Ngoặc thứ nhất có dấu $-$ nên đổi thành $-%s + %s$; ngoặc thứ hai có dấu $+$ nên giữ nguyên $-%s + %s$." % (a, b, c, d)),
        ("Bỏ dấu ngoặc, biểu thức trở thành $H = %s - %s - %s - %s + %s$" % (f0, a, b, c, d),
         "Sai vì quên đổi dấu $-%s$ thành $+%s$." % (b, b))
    ]
    list_th = [
        ("\\True Sau chặng đầu tiên $%s - (%s - %s)$, thang máy dừng ở tầng $%s$" % (fmt_p(f0), a, b, f_mid),
         "Ta có $%s - %s = %s$, nên $%s - %s = %s$." % (a, b, a - b, fmt_p(f0), a - b, f_mid)),
        ("Chặng thứ hai $(- %s + %s)$ làm thang máy thay đổi $%s$ tầng" % (c, d, -(c + d)),
         "Sai vì $-%s + %s = %s$." % (c, d, -c + d))
    ]
    list_vd = [
        ("\\True Cuối hành trình, thang máy dừng tại tầng $%s$" % f_end,
         "Ta có $H = %s + (%s) = %s$." % (f_mid, -c + d, f_end)),
        ("Cuối hành trình, thang máy dừng tại tầng $%s$" % (f_end - 2 * b),
         "Sai vì kết quả đúng là tầng $%s$." % f_end)
    ]
    if f_end < 0:
        end_t = ("\\True Kết thúc hành trình, thang máy đang ở tầng hầm (dưới mặt đất)", "Vì $H = %s < 0$ nên thang máy ở tầng hầm." % f_end)
        end_f = ("Kết thúc hành trình, thang máy đang ở tầng nổi phía trên mặt đất", "Sai vì $H = %s < 0$." % f_end)
    elif f_end > 0:
        end_t = ("\\True Kết thúc hành trình, thang máy đang ở tầng nổi (trên mặt đất)", "Vì $H = %s > 0$ nên thang máy ở tầng nổi." % f_end)
        end_f = ("Kết thúc hành trình, thang máy đang ở tầng hầm", "Sai vì $H = %s > 0$." % f_end)
    else:
        end_t = ("\\True Kết thúc hành trình, thang máy dừng lại ở tầng $0$", "Vì $H = 0$ nên thang máy dừng tại mức mặt đất ($0$).")
        end_f = ("Kết thúc hành trình, thang máy đang ở tầng hầm thứ $-2$", "Sai vì $H = 0$.")
    list_vdc = [end_t, end_f]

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
