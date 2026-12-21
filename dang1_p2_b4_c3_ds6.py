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

def bt_dang1_p2_b4_c3_ds6(self):
    a = random.randint(6, 18)
    b = random.randint(5, 16)
    while a == b:
        b = random.randint(5, 16)
    c = random.randint(3, 9)
    p_ac = (-a) * c
    p_ab = (-a) * (-b)
    p_abc = (-a) * (-b) * c
    noidungcauhoi = "Cho ba số nguyên $x = -%s$, $y = -%s$ và $z = %s$." % (a, b, c)
    list_nb = [
        ("\\True Tích $x \\cdot z$ có giá trị bằng $%s$" % p_ac,
         "Nhân hai số nguyên khác dấu: $(-%s) \\cdot %s = -(%s \\cdot %s) = %s$." % (a, c, a, c, p_ac)),
        ("Tích $x \\cdot z$ là một số nguyên dương bằng $%s$" % (-p_ac),
         "Sai vì tích hai số nguyên khác dấu luôn là số nguyên âm ($%s$)." % p_ac)
    ]
    list_th = [
        ("\\True Tích $x \\cdot y$ có giá trị bằng $%s$" % p_ab,
         "Nhân hai số nguyên âm: $(-%s) \\cdot (-%s) = %s \\cdot %s = %s$." % (a, b, a, b, p_ab)),
        ("Tích $x \\cdot y$ bằng $%s$" % (-p_ab),
         "Sai vì tích của hai số nguyên âm là số nguyên dương ($%s$)." % p_ab)
    ]
    list_vd = [
        ("\\True Tích $x \\cdot y \\cdot z$ là số nguyên dương bằng $%s$" % p_abc,
         "Ta có $(-%s) \\cdot (-%s) \\cdot %s = %s \\cdot %s = %s > 0$." % (a, b, c, p_ab, c, p_abc)),
        ("Tích $x \\cdot y \\cdot z$ mang dấu âm",
         "Sai vì có $2$ thừa số âm (số chẵn) nên tích mang dấu dương ($%s$)." % p_abc)
    ]
    list_vdc = [
        ("\\True Giá trị biểu thức $x \\cdot (y + z)$ bằng $%s$" % ((-a) * (-b + c)),
         "Ta có $y + z = -%s + %s = %s$, nên $x \\cdot (y + z) = (-%s) \\cdot %s = %s$." % (b, c, -b + c, a, fmt_p(-b + c), (-a) * (-b + c))),
        ("Tổng $x \\cdot y + x \\cdot z$ nhỏ hơn $0$",
         "Sai vì $x \\cdot y + x \\cdot z = %s + (%s) = %s > 0$." % (p_ab, p_ac, p_ab + p_ac) if p_ab + p_ac > 0 else "Sai vì thực tế $x \\cdot y + x \\cdot z = %s$." % (p_ab + p_ac))
    ]
    if (-a) * (-b + c) <= 0:
        list_vdc[1] = ("Giá trị biểu thức $x \\cdot (y + z)$ bằng $%s$" % ((-a) * (-b + c) - 10),
                       "Sai vì $x \\cdot (y + z) = %s$." % ((-a) * (-b + c)))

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
