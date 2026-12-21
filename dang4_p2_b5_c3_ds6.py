# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 14:15:00 2024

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

def bt_dang4_p2_b5_c3_ds6(self):
    n = random.choice([12, 18, 20, 24])
    pos_divs = [d for d in range(1, n + 1) if n % d == 0]
    all_divs = sorted([-d for d in pos_divs] + pos_divs)
    c_pos = len(pos_divs)
    c_all = len(all_divs)
    non_d = 5 if n in (12, 18, 24) else 6
    noidungcauhoi = "Xét tập hợp tất cả các ước nguyên của số $-%s$." % n
    list_nb = [
        ("\\True Số $-%s$ có $%s$ ước nguyên dương và $%s$ ước nguyên âm" % (n, c_pos, c_pos),
         "Các ước dương của $-%s$ gồm $%s$ số là $%s$; ứng với mỗi ước dương có một số đối là ước âm." % (n, c_pos, "; ".join(str(v) for v in pos_divs))),
        ("Số $-%s$ chỉ có các ước là số nguyên âm" % n,
         "Sai vì cả ước dương và ước âm đều là ước của $-%s$." % n)
    ]
    list_th = [
        ("\\True Tất cả các ước nguyên của $-%s$ gồm $%s$ phần tử" % (n, c_all),
         "Tổng số ước nguyên là $%s + %s = %s$ phần tử." % (c_pos, c_pos, c_all)),
        ("Số $-%s$ là một ước của $-%s$" % (non_d, n),
         "Sai vì $-%s$ không chia hết cho $-%s$." % (n, non_d))
    ]
    list_vd = [
        ("\\True Ước nguyên âm lớn nhất của $-%s$ là $-1$ và ước nhỏ nhất là $-%s$" % (n, n),
         "Trong tập hợp các ước $\\{%s\\}$, phần tử âm lớn nhất là $-1$ và nhỏ nhất là $-%s$." % ("; ".join(str(v) for v in all_divs), n)),
        ("Số $0$ thuộc tập hợp các ước của $-%s$" % n,
         "Sai vì trong phép chia $a : b$, số chia $b$ bắt buộc phải khác $0$, nên $0$ không phải là ước của bất kì số nào.")
    ]
    list_vdc = [
        ("\\True Tổng tất cả $%s$ ước nguyên của $-%s$ bằng $0$" % (c_all, n),
         "Vì các ước nguyên của $-%s$ luôn chia thành từng cặp hai số đối nhau (ví dụ $-1$ và $1$, ..., $-%s$ và $%s$) nên tổng tất cả các ước bằng $0$." % (n, n, n)),
        ("Tổng tất cả các ước nguyên của $-%s$ bằng $-%s$" % (n, sum(pos_divs)),
         "Sai vì mỗi ước dương và ước âm đối nhau triệt tiêu cho tổng bằng $0$.")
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
