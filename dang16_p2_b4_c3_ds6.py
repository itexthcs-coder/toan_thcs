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

def bt_dang16_p2_b4_c3_ds6(self):
    c1 = random.randint(12, 25)
    k1 = random.randint(3, 6)
    c2 = random.randint(15, 30)
    k2 = random.randint(2, 4)
    inc = random.randint(60, 120)
    k3 = 2
    tot_chi = (-c1) * k1 + (-c2) * k2
    tot_thu = inc * k3
    net = tot_thu + tot_chi

    noidungcauhoi = "Để quản lí chi tiêu cá nhân (đơn vị: nghìn đồng), bạn Minh dùng số nguyên âm để ghi các khoản chi và số nguyên dương để ghi các khoản thu. Trong tuần, Minh có $%s$ lần chi $-%s$ nghìn đồng, $%s$ lần chi $-%s$ nghìn đồng và $%s$ lần thu $+%s$ nghìn đồng." % (k1, c1, k2, c2, k3, inc)
    list_nb = [
        ("\\True Tổng số tiền của $%s$ lần chi đầu tiên được biểu diễn bởi phép nhân $%s \\cdot (-%s) = %s$ (nghìn đồng)" % (k1, k1, c1, -k1 * c1),
         "Mỗi lần chi ghi $-%s$, nên $%s$ lần chi là $%s \\cdot (-%s) = %s$ (nghìn đồng)." % (c1, k1, k1, c1, -k1 * c1)),
        ("Tổng số tiền của $%s$ lần chi thứ hai bằng $+%s$ nghìn đồng" % (k2, k2 * c2),
         "Sai vì chi tiêu là số âm: $%s \\cdot (-%s) = %s$ (nghìn đồng)." % (k2, c2, -k2 * c2))
    ]
    list_th = [
        ("\\True Tổng số tiền cả hai đợt chi là $%s$ nghìn đồng (tức chi hết $%s$ nghìn đồng)" % (tot_chi, -tot_chi),
         "Ta có $%s \\cdot (-%s) + %s \\cdot (-%s) = (%s) + (%s) = %s$ (nghìn đồng)." % (k1, c1, k2, c2, -k1 * c1, -k2 * c2, tot_chi)),
        ("Tổng số tiền thu được sau $%s$ lần thu là $%s$ nghìn đồng" % (k3, inc),
         "Sai vì $%s \\cdot %s = %s$ (nghìn đồng)." % (k3, inc, tot_thu))
    ]
    list_vd = [
        ("\\True Cân đối thu chi trong tuần, số tiền chênh lệch là $%s$ nghìn đồng" % net,
         "Ta tính $%s + (%s) = %s$ (nghìn đồng)." % (tot_thu, tot_chi, net)),
        ("Tổng số tiền chi nhiều hơn tổng số tiền thu",
         "Sai vì thu là $%s$ nghìn đồng còn chi hết $%s$ nghìn đồng." % (tot_thu, -tot_chi) if tot_thu > -tot_chi else "Sai vì cần đối chiếu số tiền $%s$ và $%s$." % (tot_thu, -tot_chi))
    ]
    if tot_thu <= -tot_chi:
        list_vd[1] = ("Tổng số tiền thu nhiều hơn tổng số tiền chi",
                      "Sai vì tổng thu $%s$ không lớn hơn tổng chi $%s$." % (tot_thu, -tot_chi))
    list_vdc = [
        ("\\True Nếu số tiền ban đầu của Minh là $200$ nghìn đồng thì cuối tuần Minh còn $%s$ nghìn đồng" % (200 + net),
         "Số tiền cuối tuần là $200 + (%s) = %s$ (nghìn đồng)." % (net, 200 + net)),
        ("Nếu chi thêm $2$ lần nữa, mỗi lần $-%s$ nghìn đồng thì số tiền giảm đi $%s$ nghìn đồng" % (c1, c1),
         "Sai vì $2$ lần chi $-%s$ nghìn đồng là $2 \\cdot (-%s) = -%s$ (giảm đi $%s$ nghìn đồng)." % (c1, c1, 2 * c1, 2 * c1))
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
