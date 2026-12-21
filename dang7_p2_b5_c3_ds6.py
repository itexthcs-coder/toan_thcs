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

def bt_dang7_p2_b5_c3_ds6(self):
    cases = [
        (15, 1, -5, -4),
        (15, 3, -5, -2),
        (12, 2, -6, -4),
        (18, 3, -9, -6),
        (20, 2, -10, -8)
    ]
    n, u1, u2, s_sum = random.choice(cases)
    noidungcauhoi = "Gọi $a$ và $b$ ($a > b$) là hai ước nguyên của $%s$ có tổng $a + b = %s$." % (n, s_sum)
    list_nb = [
        ("\\True Trong hai ước $a$ và $b$, có một ước dương và một ước âm",
         "Vì hai số đó là $a = %s > 0$ và $b = %s < 0$ (nếu cả hai cùng âm thì tổng không ghép thành đúng cặp ước có tổng $%s$; cụ thể các ước dương đều cộng nhau dương nên cần $b < 0$)." % (u1, u2, s_sum)),
        ("Cả hai số $a$ và $b$ đều là ước âm của $%s$" % n,
         "Sai vì $a = %s > 0$ và $b = %s < 0$." % (u1, u2))
    ]
    list_th = [
        ("\\True Hai ước thỏa mãn bài toán là $a = %s$ và $b = %s$" % (u1, u2),
         "Kiểm tra: $%s$ và $%s$ đều là ước của $%s$, đồng thời $%s + (%s) = %s$." % (u1, u2, n, u1, u2, s_sum)),
        ("Giá trị của ước $b$ bằng $-%s$" % n,
         "Sai vì $-%s$ cộng với mọi ước khác của $%s$ không thể bằng $%s$." % (n, n, s_sum))
    ]
    list_vd = [
        ("\\True Tích $a \\cdot b$ của hai ước đó bằng $%s$" % (u1 * u2),
         "Ta có $a \\cdot b = %s \\cdot (%s) = %s$." % (u1, u2, u1 * u2)),
        ("Tích $a \\cdot b$ là một số nguyên dương",
         "Sai vì $a$ và $b$ trái dấu nên $a \\cdot b = %s < 0$." % (u1 * u2))
    ]
    list_vdc = [
        ("\\True Hiệu $a - b$ bằng $%s$" % (u1 - u2),
         "Ta có $a - b = %s - (%s) = %s$." % (u1, u2, u1 - u2)),
        ("Tổng bình phương hay tích của hai ước bằng $%s$" % (u1 - u2) if False else "Hiệu $b - a$ là số nguyên dương",
         "Sai vì $b < a$ nên $b - a = %s < 0$." % (u2 - u1))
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
