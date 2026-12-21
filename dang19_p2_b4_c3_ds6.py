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

def bt_dang19_p2_b4_c3_ds6(self):
    h0 = random.randint(40, 80)
    m1 = random.randint(4, 7)
    v1 = random.randint(12, 18)
    m2 = random.randint(3, 5)
    v2 = random.randint(8, 14)
    h1 = -h0 + m1 * (-v1)
    h2 = h1 + m2 * v2
    noidungcauhoi = "Một thiết bị lặn thám hiểm đang ở độ cao $-%s\\text{ m}$ so với mực nước biển. Trong $%s$ phút đầu, mỗi phút độ cao thay đổi $-%s\\text{ m}$ (lặn xuống). Sau đó trong $%s$ phút tiếp theo, mỗi phút thiết bị nổi lên $+%s\\text{ m}$." % (h0, m1, v1, m2, v2)
    list_nb = [
        ("\\True Trong $%s$ phút đầu, độ cao của thiết bị thay đổi là $%s \\cdot (-%s) = %s\\text{ m}$" % (m1, m1, v1, m1 * (-v1)),
         "Mỗi phút thay đổi $-%s\\text{ m}$, nên sau $%s$ phút là $%s \\cdot (-%s) = %s\\text{ m}$." % (v1, m1, m1, v1, m1 * (-v1))),
        ("Trong $%s$ phút tiếp theo, độ cao thay đổi là $-%s\\text{ m}$" % (m2, m2 * v2),
         "Sai vì thiết bị nổi lên (tăng độ cao) nên thay đổi $+%s \\cdot %s = +%s\\text{ m}$." % (m2, v2, m2 * v2))
    ]
    list_th = [
        ("\\True Sau $%s$ phút đầu tiên, độ cao của thiết bị là $%s\\text{ m}$" % (m1, h1),
         "Ta có $(-%s) + %s \\cdot (-%s) = -%s - %s = %s\\text{ m}$." % (h0, m1, v1, h0, m1 * v1, h1)),
        ("Sau $%s$ phút đầu tiên, độ cao của thiết bị là $%s\\text{ m}$" % (m1, h1 + 2 * v1),
         "Sai vì độ cao đúng là $%s\\text{ m}$." % h1)
    ]
    list_vd = [
        ("\\True Cuối hành trình, thiết bị đang ở độ cao $%s\\text{ m}$" % h2,
         "Ta có $%s + %s \\cdot %s = %s + %s = %s\\text{ m}$." % (h1, m2, v2, h1, m2 * v2, h2)),
        ("Cuối hành trình, thiết bị đã nổi lên trên mực nước biển",
         "Sai vì độ cao cuối cùng là $%s < 0$ (vẫn ở dưới mực nước biển)." % h2)
    ]
    diff_start = h2 - (-h0)
    if diff_start < 0:
        d_t = ("\\True So với vị trí ban đầu ($-%s\\text{ m}$), vị trí cuối cùng sâu hơn $%s\\text{ m}$" % (h0, -diff_start),
               "Vì $%s < -%s$, chênh lệch là $(-%s) - (%s) = %s\\text{ m}$." % (h2, h0, h0, h2, -diff_start))
        d_f = ("Vị trí cuối cùng nằm cao hơn vị trí ban đầu", "Sai vì $%s < -%s$." % (h2, h0))
    else:
        d_t = ("\\True So với vị trí ban đầu ($-%s\\text{ m}$), vị trí cuối cùng cao hơn hoặc bằng $%s\\text{ m}$" % (h0, diff_start),
               "Vì $%s \\ge -%s$, chênh lệch là $%s - (-%s) = %s\\text{ m}$." % (h2, h0, h2, h0, diff_start))
        d_f = ("Vị trí cuối cùng sâu hơn vị trí ban đầu", "Sai vì $%s \\ge -%s$." % (h2, h0))
    list_vdc = [d_t, d_f]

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
