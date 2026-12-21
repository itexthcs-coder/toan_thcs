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

def bt_dang3_p2_b5_c3_ds6(self):
    c = random.choice([2, 3, 4])
    q = random.randint(6, 14)
    b = random.randint(14, 28)
    a = b + c * q
    d = random.randint(24, 42)
    e = random.randint(10, 20)
    f = random.choice([4, 5, 6])
    p1 = -q
    p2 = (d - e) * f
    m_val = p1 + p2
    expr = "(%s - %s) : (-%s) + (%s - %s) \\cdot %s" % (a, b, c, d, e, f)
    noidungcauhoi = "Cho biểu thức $M = %s$." % expr
    list_nb = [
        ("\\True Kết quả trong dấu ngoặc thứ nhất $(%s - %s)$ bằng $%s$" % (a, b, a - b),
         "Ta có $%s - %s = %s$." % (a, b, a - b)),
        ("Giá trị của phép chia $(%s - %s) : (-%s)$ bằng $+%s$" % (a, b, c, q),
         "Sai vì $%s : (-%s) = %s$." % (a - b, c, p1))
    ]
    list_th = [
        ("\\True Giá trị của phần tích $(%s - %s) \\cdot %s$ bằng $%s$" % (d, e, f, p2),
         "Ta có $(%s - %s) \\cdot %s = %s \\cdot %s = %s$." % (d, e, f, d - e, f, p2)),
        ("Khi tính $M$, ta thực hiện phép cộng trước phép chia",
         "Sai vì theo thứ tự thực hiện phép tính, ta tính trong ngoặc trước, sau đó nhân chia trước rồi mới cộng trừ.")
    ]
    list_vd = [
        ("\\True Giá trị của biểu thức $M$ bằng $%s$" % m_val,
         "Ta có $M = (%s) + %s = %s$." % (p1, p2, m_val)),
        ("Giá trị của biểu thức $M$ bằng $%s$" % (q + p2),
         "Sai vì kết quả đúng là $M = %s$." % m_val)
    ]
    list_vdc = [
        ("\\True Số $M$ chia hết cho $2$" if m_val % 2 == 0 else "\\True Số $M$ là một số lẻ",
         "Vì $M = %s$ nên khẳng định này đúng." % m_val),
        ("Giá trị của $M$ là một số nguyên âm",
         "Sai vì $M = %s > 0$." % m_val)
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
