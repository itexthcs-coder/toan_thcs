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

def bt_dang20_p2_b4_c3_ds6(self):
    n_q = random.choice([20, 25, 30])
    d1 = random.choice([4, 5])
    d2 = random.choice([2, 3])
    k1 = random.randint(12, n_q - 6)
    k2 = random.randint(3, 5)
    k3 = n_q - k1 - k2
    pts_wrong = k2 * (-d2)
    total_pts = k1 * d1 + pts_wrong
    max_pts = n_q * d1

    noidungcauhoi = "Một bài thi gồm $%s$ câu hỏi với quy tắc: mỗi câu trả lời đúng được $+%s$ điểm, mỗi câu trả lời sai được $-%s$ điểm, câu bỏ trống được $0$ điểm. Bạn Lan trả lời đúng $%s$ câu, sai $%s$ câu và bỏ trống số câu còn lại." % (n_q, d1, d2, k1, k2)
    list_nb = [
        ("\\True Số câu bạn Lan bỏ trống là $%s$ câu" % k3,
         "Số câu bỏ trống là $%s - %s - %s = %s$ (câu)." % (n_q, k1, k2, k3)),
        ("Tổng số điểm của $%s$ câu bỏ trống là $%s$ điểm" % (k3, k3),
         "Sai vì mỗi câu bỏ trống được $0$ điểm nên $%s \\cdot 0 = 0$ điểm." % k3)
    ]
    list_th = [
        ("\\True Tổng số điểm từ $%s$ câu trả lời sai của Lan là $%s \\cdot (-%s) = %s$ điểm" % (k2, k2, d2, pts_wrong),
         "Mỗi câu sai tính $-%s$ điểm nên $%s$ câu sai là $%s \\cdot (-%s) = %s$ điểm." % (d2, k2, k2, d2, pts_wrong)),
        ("Nếu trả lời đúng cả $%s$ câu thì số điểm tối đa đạt được là $%s$ điểm" % (n_q, max_pts - d1),
         "Sai vì điểm tối đa là $%s \\cdot %s = %s$ (điểm)." % (n_q, d1, max_pts))
    ]
    list_vd = [
        ("\\True Tổng số điểm của bạn Lan đạt được là $%s$ điểm" % total_pts,
         "Ta có $%s \\cdot %s + %s \\cdot (-%s) + %s \\cdot 0 = %s + (%s) + 0 = %s$ (điểm)." % (k1, d1, k2, d2, k3, k1 * d1, pts_wrong, total_pts)),
        ("Tổng số điểm của bạn Lan đạt được là $%s$ điểm" % (k1 * d1 + k2 * d2),
         "Sai vì các câu sai phải nhân với $-%s$, không phải $+%s$." % (d2, d2))
    ]
    list_vdc = [
        ("\\True Điểm của bạn Lan kém điểm tối đa của bài thi là $%s$ điểm" % (max_pts - total_pts),
         "Chênh lệch so với điểm tối đa là $%s - %s = %s$ (điểm)." % (max_pts, total_pts, max_pts - total_pts)),
        ("Nếu trả lời sai toàn bộ $%s$ câu thì số điểm nhận được là $%s$ điểm" % (n_q, n_q * d2),
         "Sai vì $%s \\cdot (-%s) = -%s$ (điểm)." % (n_q, d2, n_q * d2))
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
