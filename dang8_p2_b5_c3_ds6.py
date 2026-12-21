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

def bt_dang8_p2_b5_c3_ds6(self):
    m = random.choice([3, 4, 5])
    k1 = random.randint(2, 6)
    k2 = random.randint(2, 5)
    noidungcauhoi = "Cho hai số nguyên $a$ và $b$ thỏa mãn $a \\;\\vdots\\; (-%s)$ và $b \\;\\vdots\\; (-%s)$." % (m, m)
    list_nb = [
        ("\\True Tổng $a + b$ luôn chia hết cho $-%s$" % m,
         "Theo tính chất chia hết của tổng: hai số cùng chia hết cho $-%s$ thì tổng của chúng chia hết cho $-%s$." % (m, m)),
        ("Hiệu $a - b$ chỉ chia hết cho $-%s$ khi $a > b$" % m,
         "Sai vì với mọi số nguyên $a, b$ cùng chia hết cho $-%s$, hiệu $a - b$ luôn chia hết cho $-%s$ không cần điều kiện $a > b$." % (m, m))
    ]
    list_th = [
        ("\\True Cả $a$ và $b$ đều chia hết cho $%s$" % m,
         "Vì nếu $b$ là ước của $x$ thì $-b$ cũng là ước của $x$, nên chia hết cho $-%s$ cũng chia hết cho $%s$." % (m, m)),
        ("Số $a + %s$ không chia hết cho $%s$" % (m + 1, m),
         "Sai? Khoan: vì $a \\;\\vdots\\; %s$ còn $(%s)$ không chia hết cho $%s$, nên $a + %s$ KHÔNG chia hết cho $%s$ là ĐÚNG! Chú ý tránh nhầm!",
         "Wait")
    ]
    list_th[1] = ("Số $a + %s$ luôn chia hết cho $%s$" % (m + 1, m),
                  "Sai vì $a \\;\\vdots\\; %s$ nhưng $%s$ không chia hết cho $%s$, nên $a + %s$ không chia hết cho $%s$." % (m, m + 1, m, m + 1, m))
    list_vd = [
        ("\\True Biểu thức $%s \\cdot a - %s \\cdot b$ luôn chia hết cho $-%s$" % (k1, k2, m),
         "Vì $a \\;\\vdots\\; (-%s)$ nên $(%s \\cdot a) \\;\\vdots\\; (-%s)$; tương tự $(%s \\cdot b) \\;\\vdots\\; (-%s)$, suy ra hiệu $(%s \\cdot a - %s \\cdot b) \\;\\vdots\\; (-%s)$." % (m, k1, m, k2, m, k1, k2, m)),
        ("Tích $a \\cdot b$ chỉ chia hết cho $-%s$ chứ không chia hết cho $%s$" % (m, m * m),
         "Sai vì $a = (-%s) \\cdot p$ và $b = (-%s) \\cdot q$, nên $a \\cdot b = %s \\cdot p \\cdot q$ chia hết cho $%s$." % (m, m, m * m, m * m))
    ]
    list_vdc = [
        ("\\True Nếu thay $b$ bởi $b + %s$ thì tổng $a + (b + %s)$ chia hết cho $-%s$" % (m, m, m),
         "Vì $a \\;\\vdots\\; (-%s)$, $b \\;\\vdots\\; (-%s)$ và $%s \\;\\vdots\\; (-%s)$ nên tổng ba số chia hết cho $-%s$." % (m, m, m, m, m)),
        ("Hiệu $a - b$ không chia hết cho $%s$" % m,
         "Sai vì $a - b$ luôn chia hết cho $%s$." % m)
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
