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

def bt_dang19_p2_b3_c3_ds6(self):
    t0 = -random.randint(6, 12)
    u1 = random.randint(9, 15)
    d1 = random.randint(2, 6)
    d2 = random.randint(7, 13)
    u2 = random.randint(1, 5)
    t_end = t0 + (u1 - d1) - (d2 - u2)
    t_city = random.randint(20, 30)
    diff_city = t_city - t_end
    expr = "(%s) + (%s - %s) - (%s - %s)" % (t0, u1, d1, d2, u2)
    noidungcauhoi = "Nhiệt độ ban đầu tại một trạm khí tượng vùng cao là $%s^\\circ\\text{C}$. Sau một ngày thời tiết thay đổi, nhiệt độ cuối ngày (độ C) được tính bởi biểu thức $T = %s$." % (t0, expr)
    list_nb = [
        ("\\True Bỏ tất cả dấu ngoặc ở hai vế thay đổi, ta có $T = %s + %s - %s - %s + %s$" % (t0, u1, d1, d2, u2),
         "Ngoặc thứ nhất có dấu $+$ giữ nguyên dấu; ngoặc thứ hai có dấu $-$ đổi dấu thành $-%s + %s$." % (d2, u2)),
        ("Bỏ dấu ngoặc biểu thức, ta có $T = %s + %s - %s - %s - %s$" % (t0, u1, d1, d2, u2),
         "Sai vì $-%s$ bên trong ngoặc có dấu $-$ đứng trước phải đổi thành $+%s$." % (u2, u2))
    ]
    list_th = [
        ("\\True Trong ngày, tổng độ biến thiên của biểu thức $(%s - %s) - (%s - %s)$ bằng $%s^\\circ\\text{C}$" % (u1, d1, d2, u2, (u1 - d1) - (d2 - u2)),
         "Ta có $(%s - %s) - (%s - %s) = %s - %s = %s$." % (u1, d1, d2, u2, u1 - d1, d2 - u2, (u1 - d1) - (d2 - u2))),
        ("Phần trừ $(%s - %s)$ tương ứng với việc nhiệt độ tăng thêm $%s^\\circ\\text{C}$" % (d2, u2, d2 - u2),
         "Sai vì phía trước là dấu $-$ và $%s > %s$, nên đây là mức giảm đi $%s^\\circ\\text{C}$." % (d2, u2, d2 - u2))
    ]
    list_vd = [
        ("\\True Nhiệt độ cuối ngày tại trạm khí tượng là $%s^\\circ\\text{C}$" % t_end,
         "Ta có $T = (%s) + (%s) = %s^\\circ\\text{C}$." % (t0, (u1 - d1) - (d2 - u2), t_end)),
        ("Nhiệt độ cuối ngày tại trạm khí tượng là $%s^\\circ\\text{C}$" % (t_end - 2 * u2),
         "Sai vì nhiệt độ đúng cuối ngày là $%s^\\circ\\text{C}$." % t_end)
    ]
    list_vdc = [
        ("\\True Cùng lúc đó ở thành phố có nhiệt độ $%s^\\circ\\text{C}$, chênh lệch nhiệt độ giữa thành phố và trạm khí tượng là $%s^\\circ\\text{C}$" % (t_city, diff_city),
         "Độ chênh lệch là $%s - (%s) = %s^\\circ\\text{C}$." % (t_city, t_end, diff_city)),
        ("Nhiệt độ cuối ngày tại trạm khí tượng cao hơn $0^\\circ\\text{C}$" if t_end <= 0 else "Nhiệt độ cuối ngày tại trạm khí tượng dưới $0^\\circ\\text{C}$",
         "Sai vì nhiệt độ cuối ngày là $%s^\\circ\\text{C}$." % t_end)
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
