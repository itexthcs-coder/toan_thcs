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

def bt_dang1_p2_b5_c3_ds6(self):
    b = random.randint(6, 15)
    q = random.randint(8, 19)
    while b == q:
        q = random.randint(8, 19)
    a = b * q
    noidungcauhoi = "Từ phép chia hết số tự nhiên $%s : %s = %s$." % (a, b, q)
    list_nb = [
        ("\\True Thương của phép chia $%s : (-%s)$ bằng $-%s$" % (a, b, q),
         "Số bị chia và số chia khác dấu nên thương mang dấu âm: $%s : (-%s) = -%s$." % (a, b, q)),
        ("Thương của phép chia $(-%s) : (-%s)$ bằng $-%s$" % (a, b, q),
         "Sai vì hai số nguyên âm chia cho nhau cho thương dương ($%s$)." % q)
    ]
    list_th = [
        ("\\True Số $-%s$ chia hết cho $-%s$ và thương là $%s$" % (a, b, q),
         "Vì $-%s = (-%s) \\cdot %s$ nên $(-%s) \\;\\vdots\\; (-%s)$ và $(-%s) : (-%s) = %s$." % (a, b, q, a, b, a, b, q)),
        ("Số $%s$ là một ước của $-%s$" % (a, b),
         "Sai vì $-%s$ là ước của $%s$, còn $%s$ là bội của $-%s$." % (b, a, a, b))
    ]
    list_vd = [
        ("\\True Số $-%s$ là một bội của số $-%s$" % (a, b),
         "Vì $-%s = (-%s) \\cdot %s$ nên $-%s$ chia hết cho $-%s$, tức là $-%s$ là bội của $-%s$." % (a, b, q, a, b, a, b)),
        ("Số $-%s$ không phải là ước của $%s$" % (q, a),
         "Sai vì $%s : (-%s) = -%s$ là phép chia hết nên $-%s$ là ước của $%s$." % (a, q, b, q, a))
    ]
    list_vdc = [
        ("\\True Tổng các thương của $(-%s) : %s$ và $%s : (-%s)$ bằng $-%s$" % (a, b, a, b, 2 * q),
         "Ta có $(-%s) + (-%s) = -%s$." % (q, q, 2 * q)),
        ("Tích của hai thương $(-%s) : %s$ và $(-%s) : (-%s)$ là một số nguyên dương" % (a, b, a, b),
         "Sai vì $(-%s) \\cdot %s = -%s < 0$." % (q, q, q * q))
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
