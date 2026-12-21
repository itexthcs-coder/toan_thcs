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

def bt_dang3_p2_b3_c3_ds6(self):
    x1 = random.randint(40, 90)
    x2 = random.randint(15, 45)
    x3 = random.randint(12, 38)
    x4 = random.randint(20, 65)
    while len({x1, x2, x3, x4}) < 4:
        x3 = random.randint(12, 38)
        x4 = random.randint(20, 65)
    val = x1 - x2 - x3 + x4
    noidungcauhoi = "Cho biểu thức $P = %s - %s - %s + %s$." % (x1, x2, x3, x4)
    list_nb = [
        ("\\True Có thể viết $P = (%s + %s) - (%s + %s)$" % (x1, x4, x2, x3),
         "Đổi vị trí kèm dấu rồi đặt ngoặc: $P = (%s + %s) + (-%s - %s) = (%s + %s) - (%s + %s)$." % (x1, x4, x2, x3, x1, x4, x2, x3)),
        ("Có thể viết $P = (%s + %s) - (%s - %s)$" % (x1, x4, x2, x3),
         "Sai vì đặt dấu $-$ trước ngoặc thì $-%s - %s$ phải thành $-(%s + %s)$." % (x2, x3, x2, x3))
    ]
    list_th = [
        ("\\True Nếu đặt dấu ngoặc cho ba số hạng cuối với dấu $-$ đứng trước, ta được $P = %s - (%s + %s - %s)$" % (x1, x2, x3, x4),
         "Đổi dấu cả ba số hạng $-%s - %s + %s$ khi đưa vào trong ngoặc có dấu $-$ phía trước: $P = %s - (%s + %s - %s)$." % (x2, x3, x4, x1, x2, x3, x4)),
        ("Nếu đặt dấu ngoặc cho ba số hạng cuối, ta được $P = %s - (%s + %s + %s)$" % (x1, x2, x3, x4),
         "Sai vì số hạng $+%s$ khi vào trong ngoặc có dấu $-$ phía trước phải đổi thành $-%s$." % (x4, x4))
    ]
    list_vd = [
        ("\\True Giá trị của biểu thức $P$ bằng $%s$" % val,
         "Ta có $P = (%s + %s) - (%s + %s) = %s - %s = %s$." % (x1, x4, x2, x3, x1 + x4, x2 + x3, val)),
        ("Giá trị của biểu thức $P$ bằng $%s$" % (x1 - x2 + x3 - x4),
         "Sai vì tính đúng là $P = %s - %s = %s$." % (x1 + x4, x2 + x3, val))
    ]
    list_vdc = [
        ("\\True Số đối của $P$ bằng $%s$" % (-val),
         "Vì $P = %s$ nên số đối của $P$ là $%s$." % (val, -val)),
        ("Biểu thức $P$ bằng với $%s - %s + %s + %s$" % (x1, x2, x3, x4),
         "Sai vì $-%s$ đã bị đổi sai dấu thành $+%s$." % (x3, x3))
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
