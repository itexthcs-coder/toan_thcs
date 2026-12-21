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

def bt_dang5_p2_b4_c3_ds6(self):
    pair = random.choice([(-25, 4, -100), (-8, 125, -1000), (-50, 2, -100), (-20, 5, -100)])
    p1, p2, prod12 = pair
    a = -random.randint(11, 29)
    b = random.randint(2, 5)
    while abs(a) == b:
        b = random.randint(2, 5)
    prod34 = a * b
    ans = prod12 * prod34
    expr = "(%s) \\cdot (%s) \\cdot %s \\cdot %s" % (p1, a, p2, b)
    noidungcauhoi = "Cho biểu thức $A = %s$." % expr
    list_nb = [
        ("\\True Nhóm hợp lí theo tính chất giao hoán và kết hợp, ta có $A = [(%s) \\cdot %s] \\cdot [(%s) \\cdot %s]$" % (p1, p2, a, b),
         "Đổi chỗ và nhóm hai cặp thừa số cho tích tròn trăm/tròn nghìn và tích gọn."),
        ("Giá trị của cặp tích $(%s) \\cdot %s$ bằng $%s$" % (p1, p2, -prod12),
         "Sai vì $(%s) \\cdot %s = %s$." % (p1, p2, prod12))
    ]
    list_th = [
        ("\\True Giá trị của cặp tích $(%s) \\cdot %s$ bằng $%s$" % (a, b, prod34),
         "Ta có $(%s) \\cdot %s = %s$." % (a, b, prod34)),
        ("Tích $A$ là một số nguyên âm",
         "Sai vì trong tích $A$ có $2$ thừa số âm là $%s$ và $%s$ (số chẵn) nên $A > 0$." % (p1, a))
    ]
    list_vd = [
        ("\\True Giá trị của biểu thức $A$ bằng $%s$" % ans,
         "Ta có $A = (%s) \\cdot (%s) = %s$." % (prod12, prod34, ans)),
        ("Giá trị của biểu thức $A$ bằng $%s$" % (-ans),
         "Sai vì tích hai số âm $%s$ và $%s$ là số nguyên dương $%s$." % (prod12, prod34, ans))
    ]
    list_vdc = [
        ("\\True Nếu đổi dấu thừa số $%s$ thành $-%s$ thì tích mới bằng $%s$" % (b, b, -ans),
         "Khi đổi dấu một thừa số thì tích đổi dấu thành $-%s$." % ans),
        ("Giá trị của $A$ thay đổi nếu viết thành $%s \\cdot (%s) \\cdot (%s) \\cdot %s$" % (b, p2, a, p1),
         "Sai vì theo tính chất giao hoán, thay đổi thứ tự các thừa số không làm thay đổi tích.")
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
