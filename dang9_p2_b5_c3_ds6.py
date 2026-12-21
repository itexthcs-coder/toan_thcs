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

def bt_dang9_p2_b5_c3_ds6(self):
    a_ex = random.choice([-12, -9, -7, 8, 11, 15])
    noidungcauhoi = "Xét hai số nguyên khác $0$ là $a$ và $b$ thỏa mãn đồng thời $a \\;\\vdots\\; b$ và $b \\;\\vdots\\; a$."
    list_nb = [
        ("\\True Nếu $a = b$ thì điều kiện $a \\;\\vdots\\; b$ và $b \\;\\vdots\\; a$ luôn đúng",
         "Mọi số nguyên khác $0$ đều chia hết cho chính nó, với thương bằng $1$."),
        ("Không tồn tại cặp số nguyên khác nhau $a \\neq b$ nào thỏa mãn điều kiện trên",
         "Sai vì mọi cặp hai số nguyên đối nhau khác $0$ (như $%s$ và $%s$) đều chia hết cho nhau." % (a_ex, -a_ex))
    ]
    list_th = [
        ("\\True Nếu $a \\neq b$ thì bắt buộc $a$ và $b$ là hai số nguyên đối nhau ($b = -a$)",
         "Vì $a \\;\\vdots\\; b$ và $b \\;\\vdots\\; a$ nên $|a| = |b|$, mà $a \\neq b$ suy ra $b = -a$."),
        ("Nếu $a = %s$ và $b \\neq a$ thì không tìm được số nguyên $b$ thỏa mãn" % a_ex,
         "Sai vì chọn $b = %s$ thì $a \\;\\vdots\\; b$ và $b \\;\\vdots\\; a$ đều với thương bằng $-1$." % (-a_ex))
    ]
    list_vd = [
        ("\\True Thương $a : b$ chỉ có thể nhận giá trị là $1$ hoặc $-1$",
         "Khi $a = b$ thì $a : b = 1$; khi $b = -a$ thì $a : b = -1$."),
        ("Thương $a : b$ có thể bằng $2$ hoặc $-2$",
         "Sai vì nếu $a : b = 2$ thì $|a| = 2|b| > |b|$, khi đó $b$ không thể chia hết cho $a$.")
    ]
    list_vdc = [
        ("\\True Khi $a \\neq b$, tổng $a + b$ luôn bằng $0$",
         "Vì $a$ và $b$ là hai số đối nhau nên $a + b = 0$."),
        ("Khi $a \\neq b$, tích $a \\cdot b$ có thể là một số nguyên dương",
         "Sai vì $a$ và $b = -a$ trái dấu nên $a \\cdot b = -(a^2)$ luôn là số nguyên âm.")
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
