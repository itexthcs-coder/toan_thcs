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

def bt_dang18_p2_b3_c3_ds6(self):
    s0 = random.randint(250, 450)
    t1 = random.randint(120, 220)
    t2 = random.randint(80, 160)
    c1 = random.randint(140, 240)
    c2 = random.randint(90, 170)
    total_thu = t1 + t2
    total_chi = c1 + c2
    s_end = s0 + total_thu - total_chi
    noidungcauhoi = "Đầu tháng, quỹ lớp 6A còn $%s$ nghìn đồng. Trong tháng, lớp có hai khoản thu là $%s$ nghìn đồng và $%s$ nghìn đồng, đồng thời chi hai khoản hết $%s$ nghìn đồng và $%s$ nghìn đồng. Số tiền quỹ cuối tháng (nghìn đồng) được biểu diễn bởi $Q = %s + (%s + %s) - %s - %s$." % (s0, t1, t2, c1, c2, s0, t1, t2, c1, c2)
    list_nb = [
        ("\\True Đặt dấu ngoặc cho hai khoản chi, ta có $Q = %s + (%s + %s) - (%s + %s)$" % (s0, t1, t2, c1, c2),
         "Đặt dấu $-$ trước ngoặc cho $-%s - %s$ ta được $-(%s + %s)$." % (c1, c2, c1, c2)),
        ("Đặt dấu ngoặc cho hai khoản chi, ta có $Q = %s + (%s + %s) - (%s - %s)$" % (s0, t1, t2, c1, c2),
         "Sai vì đặt dấu $-$ trước ngoặc phải đổi dấu $-%s$ thành $+%s$." % (c2, c2))
    ]
    list_th = [
        ("\\True Tổng số tiền chi trong tháng là $%s$ nghìn đồng" % total_chi,
         "Ta có $%s + %s = %s$ (nghìn đồng)." % (c1, c2, total_chi)),
        ("Bỏ ngoặc biểu thức thu được $Q = %s - %s - %s - %s - %s$" % (s0, t1, t2, c1, c2),
         "Sai vì trước ngoặc $(%s + %s)$ là dấu $+$ nên giữ nguyên dấu $+%s + %s$." % (t1, t2, t1, t2))
    ]
    list_vd = [
        ("\\True Số tiền quỹ lớp cuối tháng là $%s$ nghìn đồng" % s_end,
         "Ta có $Q = %s + %s - %s = %s$ (nghìn đồng)." % (s0, total_thu, total_chi, s_end)),
        ("Số tiền quỹ lớp cuối tháng là $%s$ nghìn đồng" % (s0 + total_thu - c1 + c2),
         "Sai vì khoản chi $%s$ phải trừ đi, cho kết quả $%s$ nghìn đồng." % (c2, s_end))
    ]
    delta = total_thu - total_chi
    if delta >= 0:
        d_true = ("\\True Cuối tháng quỹ lớp tăng thêm $%s$ nghìn đồng so với đầu tháng" % delta,
                  "Vì tổng thu $%s$ lớn hơn hoặc bằng tổng chi $%s$ nên quỹ tăng $%s - %s = %s$ nghìn đồng." % (total_thu, total_chi, total_thu, total_chi, delta))
        d_false = ("Cuối tháng quỹ lớp ít hơn đầu tháng $%s$ nghìn đồng" % (delta + 20),
                   "Sai vì quỹ cuối tháng là $%s$ nghìn đồng." % s_end)
    else:
        d_true = ("\\True Cuối tháng quỹ lớp giảm đi $%s$ nghìn đồng so với đầu tháng" % (-delta),
                  "Vì tổng thu $%s$ nhỏ hơn tổng chi $%s$ nên quỹ giảm $%s - %s = %s$ nghìn đồng." % (total_thu, total_chi, total_chi, total_thu, -delta))
        d_false = ("Cuối tháng quỹ lớp nhiều hơn đầu tháng $%s$ nghìn đồng" % (-delta + 20),
                   "Sai vì quỹ cuối tháng là $%s < %s$." % (s_end, s0))
    list_vdc = [d_true, d_false]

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
