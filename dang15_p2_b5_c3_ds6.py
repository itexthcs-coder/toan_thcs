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

def bt_dang15_p2_b5_c3_ds6(self):
    k = random.choice([3, 4, 5])
    a1 = 2 * k
    b1 = -k
    # a1 - b1 = 3k > a1 and > b1
    a2 = -3 * k
    b2 = -k
    # a2 - b2 = -2k => a2 < a2 - b2 < b2
    noidungcauhoi = "Xét hiệu $a - b$ của hai số nguyên $a, b$ cùng là bội của $%s$." % k
    list_nb = [
        ("\\True Nếu $a = %s$ và $b = %s$ thì hiệu $a - b$ bằng $%s$" % (a1, b1, a1 - b1),
         "Ta có $%s - (%s) = %s + %s = %s$." % (a1, b1, a1, -b1, a1 - b1)),
        ("Hiệu $a - b$ của hai số nguyên luôn nhỏ hơn số bị trừ $a$",
         "Sai vì nếu số trừ $b$ là số nguyên âm (chẳng hạn $b = %s$) thì $a - b > a$." % b1)
    ]
    list_th = [
        ("\\True Với $a = %s$ và $b = %s$, hiệu $a - b$ lớn hơn cả $a$ và $b$" % (a1, b1),
         "Vì $a - b = %s$, rõ ràng $%s > %s$ và $%s > %s$." % (a1 - b1, a1 - b1, a1, a1 - b1, b1)),
        ("Không tồn tại hai số nguyên $a, b$ nào mà hiệu $a - b$ lớn hơn cả $a$ và $b$",
         "Sai vì chỉ cần chọn $b < 0$ và $a > 2b$ (ví dụ $a = %s, b = %s$) thì $a - b > a$ và $a - b > b$." % (a1, b1))
    ]
    list_vd = [
        ("\\True Với $a = %s$ và $b = %s$, hiệu $a - b$ lớn hơn $a$ nhưng nhỏ hơn $b$" % (a2, b2),
         "Ta có $a - b = (%s) - (%s) = %s$. Rõ ràng $%s < %s < %s$." % (a2, b2, a2 - b2, a2, a2 - b2, b2)),
        ("Hiệu $a - b$ luôn chia hết cho $%s$" % (2 * k),
         "Sai vì hai bội của $%s$ có hiệu chia hết cho $%s$, chưa chắc chia hết cho $%s$ (ví dụ $%s - (%s) = %s$)." % (k, k, 2 * k, a1, b1, a1 - b1))
    ]
    list_vdc = [
        ("\\True Hiệu $a - b$ luôn là một bội của $%s$" % k,
         "Vì $a \\;\\vdots\\; %s$ và $b \\;\\vdots\\; %s$ nên $(a - b) \\;\\vdots\\; %s$." % (k, k, k)),
        ("Nếu $b > 0$ và $a > 0$ thì hiệu $a - b$ có thể lớn hơn $a$",
         "Sai vì khi $b > 0$ thì $a - b < a$.")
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
