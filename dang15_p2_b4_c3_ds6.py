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

def bt_dang15_p2_b4_c3_ds6(self):
    p = random.choice([3, 5, 7, 11])
    # x*y = -p => pairs: (1, -p), (-1, p), (p, -1), (-p, 1)
    max_sum = p - 1
    min_sum = -(p - 1)
    noidungcauhoi = "Xét các cặp số nguyên $(x; y)$ thỏa mãn phương trình $x \\cdot y = -%s$." % p
    list_nb = [
        ("\\True Hai số nguyên $x$ và $y$ luôn phải khác dấu nhau",
         "Vì tích $x \\cdot y = -%s < 0$ nên $x$ và $y$ bắt buộc là hai số nguyên khác dấu." % p),
        ("Cả $x$ và $y$ đều có thể là số nguyên âm",
         "Sai vì tích hai số nguyên âm là số dương, không thể bằng $-%s$." % p)
    ]
    list_th = [
        ("\\True Cặp số $(x; y) = (-1; %s)$ thỏa mãn đẳng thức đã cho" % p,
         "Ta có $(-1) \\cdot %s = -%s$ (đúng)." % (p, p)),
        ("Cặp số $(x; y) = (-%s; -1)$ thỏa mãn đẳng thức đã cho" % p,
         "Sai vì $(-%s) \\cdot (-1) = %s \\neq -%s$." % (p, p, p))
    ]
    list_vd = [
        ("\\True Có tất cả $4$ cặp số nguyên $(x; y)$ thỏa mãn $x \\cdot y = -%s$" % p,
         "Vì $%s$ là số nguyên tố nên có đúng $4$ cặp là $(1; -%s)$, $(-1; %s)$, $(%s; -1)$, $(-%s; 1)$." % (p, p, p, p, p)),
        ("Chỉ có $2$ cặp số nguyên $(x; y)$ thỏa mãn $x \\cdot y = -%s$" % p,
         "Sai vì có $4$ cặp." )
    ]
    list_vdc = [
        ("\\True Giá trị lớn nhất của tổng $x + y$ bằng $%s$" % max_sum,
         "Tổng $x + y$ ở $4$ cặp lần lượt là $1 - %s = %s$ và $-1 + %s = %s$. Vậy giá trị lớn nhất là $%s$." % (p, min_sum, p, max_sum, max_sum)),
        ("Tích $(x + y)$ của hai cặp $(1; -%s)$ và $(-1; %s)$ bằng $%s$" % (p, p, max_sum * max_sum),
         "Sai vì $(1 - %s) \\cdot (-1 + %s) = (%s) \\cdot %s = -%s$." % (p, p, min_sum, max_sum, max_sum * max_sum))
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
