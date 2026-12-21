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

def bt_dang1_p2_b3_c3_ds6(self):
    a = random.randint(25, 85)
    b = random.randint(15, 55)
    c = random.randint(20, 75)
    d = random.randint(10, 40)
    while len({a, b, c, d}) < 4:
        b = random.randint(15, 55)
        c = random.randint(20, 75)
        d = random.randint(10, 40)
    val = -a - b + c - d
    expr = "(-%s) - %s - (-%s) + (-%s)" % (a, b, c, d)
    noidungcauhoi = "Cho biểu thức $A = %s$." % expr
    list_nb = [
        ("\\True Viết dưới dạng không có dấu ngoặc, ta được $A = -%s - %s + %s - %s$" % (a, b, c, d),
         "Bỏ dấu ngoặc theo quy tắc: $-(-%s) = +%s$ và $+(-%s) = -%s$, nên $A = -%s - %s + %s - %s$." % (c, c, d, d, a, b, c, d)),
        ("Viết dưới dạng không có dấu ngoặc, ta được $A = -%s - %s - %s - %s$" % (a, b, c, d),
         "Sai vì $-(-%s) = +%s$, không phải $-%s$." % (c, c, c))
    ]
    list_th = [
        ("\\True Có thể viết $A = %s - %s - %s - %s$" % (c, a, b, d),
         "Đổi vị trí số hạng $+%s$ kèm dấu ra đầu dãy, ta được $A = %s - %s - %s - %s$." % (c, c, a, b, d)),
        ("Đổi vị trí các số hạng ta được $A = %s - %s + %s - %s$" % (a, b, c, d),
         "Sai vì số hạng đầu là $-%s$, khi giữ nguyên ở đầu không thể đổi thành $+%s$." % (a, a))
    ]
    list_vd = [
        ("\\True Nếu đặt dấu ngoặc nhóm ba số âm, ta có $A = %s - (%s + %s + %s)$" % (c, a, b, d),
         "Khi đặt dấu ngoặc có dấu $-$ đằng trước cho $-%s - %s - %s$, ta đổi dấu thành $-(%s + %s + %s)$." % (a, b, d, a, b, d)),
        ("Nếu đặt dấu ngoặc cho ba số âm, ta có $A = %s - (%s - %s - %s)$" % (c, a, b, d),
         "Sai vì đặt dấu $-$ trước ngoặc phải đổi dấu tất cả các số hạng bên trong thành cộng.")
    ]
    list_vdc = [
        ("\\True Giá trị của biểu thức $A$ bằng $%s$" % val,
         "Ta có $A = %s - (%s + %s + %s) = %s - %s = %s$." % (c, a, b, d, c, a + b + d, val)),
        ("Giá trị của biểu thức $A$ bằng $%s$" % (val + 2 * c),
         "Sai vì tính đúng là $A = %s - %s = %s$." % (c, a + b + d, val))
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
