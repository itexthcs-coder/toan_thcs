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

def bt_dang11_p2_b4_c3_ds6(self):
    k = random.choice([1, 2])
    # Bottom: -1, k, -k, -1
    # Row 2: -k, -k^2, k
    # Row 1: k^3, -k^3
    # Top: -k^6
    b1, b2, b3, b4 = -1, k, -k, -1
    r2_1, r2_2, r2_3 = -k, -k * k, k
    r1_1, r1_2 = k**3, -(k**3)
    top = -(k**6)

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,0) rectangle (1.2,0.8) node[midway] {$-1$};\n"
        "\\draw[line width=1pt] (1.2,0) rectangle (2.4,0.8) node[midway] {$x$};\n"
        "\\draw[line width=1pt] (2.4,0) rectangle (3.6,0.8) node[midway] {$y$};\n"
        "\\draw[line width=1pt] (3.6,0) rectangle (4.8,0.8) node[midway] {$-1$};\n"
        "\\draw[line width=1pt] (0.6,0.8) rectangle (1.8,1.6) node[midway] {$%s$};\n"
        "\\draw[line width=1pt] (1.8,0.8) rectangle (3.0,1.6) node[midway] {$z$};\n"
        "\\draw[line width=1pt] (3.0,0.8) rectangle (4.2,1.6) node[midway] {$%s$};\n"
        "\\draw[line width=1pt] (1.2,1.6) rectangle (2.4,2.4) node[midway] {$m$};\n"
        "\\draw[line width=1pt] (2.4,1.6) rectangle (3.6,2.4) node[midway] {$n$};\n"
        "\\draw[line width=1pt] (1.8,2.4) rectangle (3.0,3.2) node[midway] {$p$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (r2_1, r2_3)
    )
    noidungcauhoi = "Cho tháp số nguyên gồm $4$ tầng như hình vẽ, biết rằng số trong mỗi ô ở hàng trên bằng tích hai số trong hai ô kề với nó ở hàng ngay dưới:\n" + tikz
    list_nb = [
        ("\\True Giá trị ở ô $x$ bằng $%s$" % b2,
         "Từ ô $%s = (-1) \\cdot x$, suy ra $x = %s$." % (r2_1, b2)),
        ("Giá trị ở ô $y$ bằng $%s$" % (-b3),
         "Sai vì $%s = y \\cdot (-1)$, suy ra $y = %s$." % (r2_3, b3))
    ]
    list_th = [
        ("\\True Giá trị ở ô $z$ bằng $%s$" % r2_2,
         "Ta có $z = x \\cdot y = %s \\cdot (%s) = %s$." % (b2, b3, r2_2)),
        ("Ô $z$ nhận giá trị là một số nguyên dương",
         "Sai vì $x = %s > 0$ và $y = %s < 0$ trái dấu nên $z = %s < 0$." % (b2, b3, r2_2))
    ]
    list_vd = [
        ("\\True Tích hai số $m$ và $n$ ở hàng thứ ba bằng $%s$" % top,
         "Ta có $m = (%s) \\cdot (%s) = %s$ và $n = (%s) \\cdot %s = %s$, suy ra $m \\cdot n = %s$." % (r2_1, r2_2, r1_1, r2_2, r2_3, r1_2, top)),
        ("Hai số $m$ và $n$ đều mang dấu dương",
         "Sai vì $m = %s > 0$ còn $n = %s < 0$." % (r1_1, r1_2))
    ]
    list_vdc = [
        ("\\True Số ở đỉnh tháp $p$ là số nguyên âm bằng $%s$" % top,
         "Vì $p = m \\cdot n = %s \\cdot (%s) = %s < 0$." % (r1_1, r1_2, top)),
        ("Tổng tất cả ba ô ở hàng thứ hai $(%s) + z + %s$ bằng $0$" % (r2_1, r2_3),
         "Sai vì $(%s) + (%s) + %s = %s \\neq 0$." % (r2_1, r2_2, r2_3, r2_2))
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
