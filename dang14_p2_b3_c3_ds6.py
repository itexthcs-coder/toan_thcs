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

def bt_dang14_p2_b3_c3_ds6(self):
    k = random.choice([1, 2, 3])
    # Base: [3, -2, -1; -4, 0, 4; 1, 2, -3] * k
    a_val = 3 * k
    top_m = -2 * k
    top_r = -1 * k
    mid_l = -4 * k
    b_val = 0
    c_val = 4 * k
    d_val = 1 * k
    e_val = 2 * k
    g_val = -3 * k

    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|c|c|c|}\n"
        "\\hline\n"
        "$a$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "$%s$ & $b$ & $c$ \\\\\n"
        "\\hline\n"
        "$d$ & $e$ & $g$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
        % (top_m, top_r, mid_l)
    )
    noidungcauhoi = "Cho bảng $3 \\times 3$ ô vuông như sau, biết tổng các số trong mỗi hàng, mỗi cột, mỗi đường chéo đều bằng $0$:\n" + tbl
    list_nb = [
        ("\\True Tổng tất cả $9$ số trong bảng bằng $0$",
         "Bảng gồm $3$ hàng, mỗi hàng có tổng bằng $0$ nên tổng cả bảng là $0 + 0 + 0 = 0$."),
        ("Tổng tất cả $9$ số trong bảng bằng $%s$" % (top_m + top_r + mid_l),
         "Sai vì tổng $3$ hàng bằng $0 + 0 + 0 = 0$.")
    ]
    list_th = [
        ("\\True Từ hàng đầu tiên, ta tìm được $a = %s$" % a_val,
         "Vì $a + (%s) + (%s) = 0 \\Rightarrow a - %s = 0 \\Rightarrow a = %s$." % (top_m, top_r, -top_m - top_r, a_val)),
        ("Từ cột đầu tiên, ta tìm được $d = %s$" % (-d_val),
         "Sai vì $a + (%s) + d = 0 \\Rightarrow %s - %s + d = 0 \\Rightarrow %s + d = 0 \\Rightarrow d = %s$." % (mid_l, a_val, -mid_l, a_val + mid_l, d_val))
    ]
    list_vd = [
        ("\\True Ô chính giữa $b$ nhận giá trị bằng $0$",
         "Từ đường chéo phụ: $(%s) + b + d = 0 \\Rightarrow (%s) + b + %s = 0 \\Rightarrow b = 0$." % (top_r, top_r, d_val)),
        ("Từ hàng thứ hai, ta tìm được $c = %s$" % (-c_val),
         "Sai vì $(%s) + 0 + c = 0 \\Rightarrow c = %s$." % (mid_l, c_val))
    ]
    list_vdc = [
        ("\\True Giá trị biểu thức $e - g$ bằng $%s$" % (e_val - g_val),
         "Từ đường chéo chính: $%s + 0 + g = 0 \\Rightarrow g = %s$. Từ hàng cuối: $%s + e + (%s) = 0 \\Rightarrow e = %s$. Vậy $e - g = %s - (%s) = %s$." % (a_val, g_val, d_val, g_val, e_val, e_val, g_val, e_val - g_val)),
        ("Giá trị của $e$ và $g$ đều là số nguyên âm",
         "Sai vì $e = %s > 0$ còn $g = %s < 0$." % (e_val, g_val))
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
