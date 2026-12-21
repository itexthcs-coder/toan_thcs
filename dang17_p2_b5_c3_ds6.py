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

def bt_dang17_p2_b5_c3_ds6(self):
    n_w = random.choice([150, 200, 250])
    d_w = random.choice([2, 3])
    n_m = random.choice([140, 150, 180])
    d_m = random.choice([3, 4])
    chg_w = d_w * n_w
    chg_m = (-d_m) * n_m
    tot_dm = chg_w + chg_m
    while tot_dm == 0 or abs(tot_dm) % 10 != 0:
        n_m += 10
        chg_m = (-d_m) * n_m
        tot_dm = chg_w + chg_m
    tot_m = tot_dm // 10 if tot_dm >= 0 else -((-tot_dm) // 10)

    noidungcauhoi = "Một xí nghiệp mỗi ngày may được $%s$ bộ quần áo nữ và $%s$ bộ quần áo nam. Khi may theo mẫu mới, chiều dài vải cho mỗi bộ nữ tăng $%s\\text{ dm}$ và chiều dài vải cho mỗi bộ nam giảm $%s\\text{ dm}$." % (n_w, n_m, d_w, d_m)
    list_nb = [
        ("\\True Chiều dài vải để may $%s$ bộ quần áo nữ tăng thêm $%s\\text{ dm}$" % (n_w, chg_w),
         "Ta có $%s \\cdot %s = %s\\text{ (dm)}$." % (d_w, n_w, chg_w)),
        ("Chiều dài vải để may $%s$ bộ quần áo nam tăng thêm $+%s\\text{ dm}$" % (n_m, -chg_m),
         "Sai vì mỗi bộ nam giảm $%s\\text{ dm}$ nên tổng thay đổi là $(-%s) \\cdot %s = %s\\text{ dm}$." % (d_m, d_m, n_m, chg_m))
    ]
    list_th = [
        ("\\True Tổng sự thay đổi chiều dài vải của cả hai loại (tính theo đềximét) là $%s\\text{ dm}$" % tot_dm,
         "Ta có $%s \\cdot %s + (-%s) \\cdot %s = %s + (%s) = %s\\text{ (dm)}$." % (d_w, n_w, d_m, n_m, chg_w, chg_m, tot_dm)),
        ("Tổng sự thay đổi chiều dài vải bằng $%s\\text{ dm}$" % (chg_w - chg_m),
         "Sai vì phải tính $%s + (%s) = %s\\text{ dm}$." % (chg_w, chg_m, tot_dm))
    ]
    if tot_dm > 0:
        d_vd_t = ("\\True Khi may theo mẫu mới, chiều dài vải dùng mỗi ngày tăng thêm $%s\\text{ m}$" % tot_m,
                  "Vì $%s\\text{ dm} = %s\\text{ m} > 0$ nên chiều dài vải tăng $%s\\text{ m}$." % (tot_dm, tot_m, tot_m))
        d_vd_f = ("Khi may theo mẫu mới, chiều dài vải dùng mỗi ngày giảm đi $%s\\text{ m}$" % tot_m,
                  "Sai vì kết quả là $+%s\\text{ m}$ (tăng thêm)." % tot_m)
    else:
        d_vd_t = ("\\True Khi may theo mẫu mới, chiều dài vải dùng mỗi ngày giảm đi $%s\\text{ m}$" % (-tot_m),
                  "Vì $%s\\text{ dm} = %s\\text{ m} < 0$ nên chiều dài vải giảm $%s\\text{ m}$." % (tot_dm, tot_m, -tot_m))
        d_vd_f = ("Khi may theo mẫu mới, chiều dài vải dùng mỗi ngày tăng thêm $%s\\text{ m}$" % (-tot_m),
                  "Sai vì kết quả là $%s\\text{ dm}$ nên giảm $%s\\text{ m}$." % (tot_dm, -tot_m))
    list_vd = [d_vd_t, d_vd_f]
    list_vdc = [
        ("\\True Trong biểu thức tính tổng thay đổi, phần của quần áo nam được viết dưới dạng $(-%s) \\cdot %s$" % (d_m, n_m),
         "Giảm $%s\\text{ dm}$ được hiểu là tăng $-%s\\text{ dm}$, nên nhân với $%s$ bộ được $(-%s) \\cdot %s$." % (d_m, d_m, n_m, d_m, n_m)),
        ("Chiều dài vải thay đổi trong $10$ ngày là $%s\\text{ m}$" % (tot_m * 5),
         "Sai vì trong $10$ ngày sẽ thay đổi $10 \\cdot (%s) = %s\\text{ m}$." % (tot_m, 10 * tot_m))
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
