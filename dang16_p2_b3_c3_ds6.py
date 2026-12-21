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

def bt_dang16_p2_b3_c3_ds6(self):
    # Target per box = T, e.g. T = 2 or 3 or 1
    t = random.choice([1, 2, 3])
    # Box 1: has sum T + k (excess k), Box 2: has sum T, Box 3: has sum T - k (needs card k)
    k = random.choice([4, 5, 6])
    # Box 1 cards: [k, a1, T - a1] -> sum = T + k
    a1 = -random.choice([1, 2, 3])
    b1_cards = [k, a1, t - a1]
    # Box 2 cards: [a2, b2, T - a2 - b2]
    a2 = random.choice([3, 4])
    b2 = -random.choice([2, 3])
    b2_cards = [a2, b2, t - a2 - b2]
    # Box 3 cards: [-5, 9, ...] -> sum = T - k
    c3_1 = -random.choice([4, 5, 6])
    c3_2 = random.choice([7, 8, 9])
    c3_3 = (t - k) - (c3_1 + c3_2)
    b3_cards = [c3_1, c3_2, c3_3]

    s1 = sum(b1_cards)
    s2 = sum(b2_cards)
    s3 = sum(b3_cards)
    total_all = s1 + s2 + s3

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,0) rectangle (2.6,1.2);\n"
        "\\node at (1.3,0.6) {$%s;\\, %s;\\, %s$};\n"
        "\\node[below] at (1.3,-0.1) {Hộp $1$};\n"
        "\\draw[line width=1pt] (3.4,0) rectangle (6.0,1.2);\n"
        "\\node at (4.7,0.6) {$%s;\\, %s;\\, %s$};\n"
        "\\node[below] at (4.7,-0.1) {Hộp $2$};\n"
        "\\draw[line width=1pt] (6.8,0) rectangle (9.4,1.2);\n"
        "\\node at (8.1,0.6) {$%s;\\, %s;\\, %s$};\n"
        "\\node[below] at (8.1,-0.1) {Hộp $3$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (b1_cards[0], b1_cards[1], b1_cards[2],
           b2_cards[0], b2_cards[1], b2_cards[2],
           b3_cards[0], b3_cards[1], b3_cards[2])
    )
    noidungcauhoi = "Có ba chiếc hộp đựng các tấm bìa ghi số nguyên như hình vẽ:\n" + tikz
    list_nb = [
        ("\\True Tổng các số trong Hộp $1$ ban đầu là $%s$" % s1,
         "Ta tính: $%s + %s + %s = %s$." % (b1_cards[0], fmt_p(b1_cards[1]), fmt_p(b1_cards[2]), s1)),
        ("Tổng các số trong Hộp $3$ ban đầu là $%s$" % (s3 + 4),
         "Sai vì tổng trong Hộp $3$ là $%s + %s + %s = %s$." % (fmt_p(c3_1), c3_2, fmt_p(c3_3), s3))
    ]
    list_th = [
        ("\\True Tổng tất cả $9$ tấm bìa ở cả ba hộp bằng $%s$" % total_all,
         "Ta có $%s + %s + (%s) = %s$." % (s1, s2, s3, total_all)),
        ("Nếu chuyển tấm bìa giữa các hộp thì tổng của mỗi hộp sau khi cân bằng phải bằng $%s$" % (t + 2),
         "Sai vì tổng cả $3$ hộp là $%s$, nên mỗi hộp khi bằng nhau phải có tổng là $%s : 3 = %s$." % (total_all, total_all, t))
    ]
    list_vd = [
        ("\\True Chuyển tấm bìa ghi số $%s$ từ Hộp $1$ sang Hộp $3$ thì tổng mỗi hộp đều bằng $%s$" % (k, t),
         "Hộp $1$ còn $%s - %s = %s$, Hộp $2$ đã có tổng $%s$, và Hộp $3$ có $(%s) + %s = %s$." % (s1, k, t, t, s3, k, t)),
        ("Chuyển tấm bìa ghi số $%s$ từ Hộp $1$ sang Hộp $2$ sẽ làm tổng ba hộp bằng nhau" % k,
         "Sai vì khi đó Hộp $2$ có tổng $%s$ còn Hộp $3$ vẫn chỉ có tổng $%s$." % (t + k, s3))
    ]
    list_vdc = [
        ("\\True Hiệu giữa tổng ban đầu của Hộp $1$ và tổng ban đầu của Hộp $3$ bằng $%s$" % (s1 - s3),
         "Ta có $%s - (%s) = %s$." % (s1, s3, s1 - s3)),
        ("Cần phải chuyển ít nhất $2$ tấm bìa mới làm tổng các số trong ba hộp bằng nhau",
         "Sai vì chỉ cần chuyển $1$ tấm bìa ghi số $%s$ từ Hộp $1$ sang Hộp $3$." % k)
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
