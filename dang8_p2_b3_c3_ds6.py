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

def bt_dang8_p2_b3_c3_ds6(self):
    n = random.randint(12, 42)
    a = [n + i for i in range(6)]
    expr = "%s - %s + %s - %s + %s - %s" % tuple(a)
    ans = -3
    noidungcauhoi = "Cho tổng $D = %s$." % expr
    list_nb = [
        ("\\True Nhóm thành ba cặp liên tiếp bằng dấu ngoặc, ta được $D = (%s - %s) + (%s - %s) + (%s - %s)$" % tuple(a),
         "Trước các ngoặc đều là dấu $+$ nên giữ nguyên dấu các số hạng bên trong."),
        ("Nếu đặt dấu ngoặc $D = %s - (%s + %s) - (%s + %s) - %s$" % tuple(a),
         "Sai vì đặt dấu $-$ trước ngoặc thứ nhất phải đổi $+%s$ thành $-%s$, tức là $-(%s - %s)$." % (a[2], a[2], a[1], a[2]))
    ]
    list_th = [
        ("\\True Giá trị của mỗi cặp $(%s - %s)$, $(%s - %s)$, $(%s - %s)$ đều bằng $-1$" % tuple(a),
         "Mỗi hiệu đều có số trừ lớn hơn số bị trừ $1$ đơn vị nên đều bằng $-1$."),
        ("Có thể nhóm $D = %s + (-%s + %s) + (-%s + %s) - %s$ và mỗi ngoặc bằng $-1$" % tuple(a),
         "Sai vì $-%s + %s = +1$ và $-%s + %s = +1$, không phải $-1$." % (a[1], a[2], a[3], a[4]))
    ]
    list_vd = [
        ("\\True Giá trị của biểu thức $D$ bằng $-3$",
         "Ta có $D = (-1) + (-1) + (-1) = -3$."),
        ("Giá trị của biểu thức $D$ bằng $3$",
         "Sai vì tổng của ba số $-1$ bằng $-3$.")
    ]
    list_vdc = [
        ("\\True Nếu cộng thêm số $%s$ vào biểu thức $D$ thì được giá trị mới là $%s$" % (a[5] + 1, a[5] - 2),
         "Ta có $D + %s = (-3) + %s = %s$." % (a[5] + 1, a[5] + 1, a[5] - 2)),
        ("Giá trị của $D$ thay đổi nếu thay $n = %s$ bằng một số tự nhiên lớn hơn" % n,
         "Sai vì với mọi $n$, ba cặp hiệu hai số liên tiếp vẫn bằng $(-1)+(-1)+(-1) = -3$.")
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
