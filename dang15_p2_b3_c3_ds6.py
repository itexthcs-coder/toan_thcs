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

def bt_dang15_p2_b3_c3_ds6(self):
    m = random.randint(15, 30)
    a = random.randint(5, 8)
    b = random.randint(2, 4)
    # T = {x in Z | -a < x <= b} -> -(a-1) .. b
    t_elems = list(range(-a + 1, b + 1))
    t_sum = sum(t_elems)
    t_count = len(t_elems)
    noidungcauhoi = "Cho hai tập hợp $S = \\{x \\in \\mathbb{Z} \\mid -%s \\le x \\le %s\\}$ và $T = \\{x \\in \\mathbb{Z} \\mid -%s < x \\le %s\\}$." % (m, m, a, b)
    list_nb = [
        ("\\True Tổng tất cả các phần tử của tập hợp $S$ bằng $0$",
         "Tập hợp $S$ gồm số $0$ và $%s$ cặp số đối nhau nên tổng bằng $0$." % m),
        ("Số lượng phần tử của tập hợp $S$ bằng $%s$" % (2 * m),
         "Sai vì tính cả số $0$ thì $S$ có $%s + 1 + %s = %s$ phần tử." % (m, m, 2 * m + 1))
    ]
    list_th = [
        ("\\True Tập hợp $T$ có tất cả $%s$ phần tử" % t_count,
         "Các phần tử của $T$ là các số nguyên từ $-%s$ đến $%s$, gồm $%s$ số." % (a - 1, b, t_count)),
        ("Số $-%s$ là phần tử nhỏ nhất của tập hợp $T$" % a,
         "Sai vì điều kiện là $-%s < x$, nên phần tử nhỏ nhất của $T$ là $-%s$." % (a, a - 1))
    ]
    list_vd = [
        ("\\True Tổng tất cả các phần tử của tập hợp $T$ bằng $%s$" % t_sum,
         "Ghép các cặp số đối từ $-%s$ đến $%s$, phần dư còn lại cho tổng bằng $%s$." % (b, b, t_sum)),
        ("Tổng tất cả các phần tử của tập hợp $T$ bằng $%s$" % (t_sum - a),
         "Sai vì $-%s$ không thuộc $T$, tổng đúng là $%s$." % (a, t_sum))
    ]
    list_vdc = [
        ("\\True Tổng tất cả các số thuộc $S$ trừ đi tổng tất cả các số thuộc $T$ bằng $%s$" % (-t_sum),
         "Ta có $0 - (%s) = %s$." % (t_sum, -t_sum)),
        ("Tổng các phần tử của tập hợp $T$ là một số nguyên dương",
         "Sai vì tổng các phần tử của $T$ bằng $%s < 0$." % t_sum)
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
