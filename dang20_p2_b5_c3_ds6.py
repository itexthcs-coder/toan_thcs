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

def bt_dang20_p2_b5_c3_ds6(self):
    t1 = random.choice([4, 5, 6])
    v1 = random.randint(12, 22)
    h1 = random.randint(40, 80)
    h2 = h1 + t1 * v1  # depth = -h2
    t2 = random.choice([3, 4, 5])
    v2 = random.randint(8, 16)
    h3 = h2 - t2 * v2  # depth = -h3

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt, ->] (0,-2.5)--(0,0.7) node[above] {Độ cao (m)};\n"
        "\\draw[line width=1pt, dashed] (-1.8,0)--(1.8,0);\n"
        "\\fill (0,0) circle (1pt) node[right] {Mực nước biển ($0$)};\n"
        "\\fill (0,-0.8) circle (1pt) node[left] {$A$ ($-%s\\text{ m}$)};\n"
        "\\fill (0,-2.0) circle (1pt) node[left] {$B$ ($-%s\\text{ m}$)};\n"
        "\\fill (0,-1.3) circle (1pt) node[right] {$C$ ($-%s\\text{ m}$)};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (h1, h2, h3)
    )
    noidungcauhoi = (
        "Quy ước mực nước biển có độ cao $0\\text{ m}$. Một tàu ngầm di chuyển theo phương thẳng đứng qua các vị trí $A, B, C$ như hình vẽ.\n"
        + tikz +
        "Tàu đi từ vị trí $A$ ($-%s\\text{ m}$) xuống vị trí $B$ ($-%s\\text{ m}$) hết $%s$ phút, sau đó từ vị trí $B$ nổi lên vị trí $C$ ($-%s\\text{ m}$) hết $%s$ phút."
        % (h1, h2, t1, h3, t2)
    )
    delta1 = -h2 - (-h1)
    delta2 = -h3 - (-h2)
    list_nb = [
        ("\\True Độ cao thay đổi từ $A$ đến $B$ là $(-%s) - (-%s) = %s\\text{ m}$" % (h2, h1, delta1),
         "Hiệu độ cao từ $A$ đến $B$ là $-%s + %s = %s\\text{ m}$." % (h2, h1, delta1)),
        ("Độ cao thay đổi từ $B$ đến $C$ mang dấu âm",
         "Sai vì từ $B$ ($-%s\\text{ m}$) lên $C$ ($-%s\\text{ m}$) là nổi lên nên thay đổi $+%s\\text{ m} > 0$." % (h2, h3, delta2))
    ]
    list_th = [
        ("\\True Tốc độ thay đổi độ cao trung bình mỗi phút từ $A$ đến $B$ là $(%s) : %s = -%s\\text{ m/phút}$" % (delta1, t1, v1),
         "Lấy độ biến thiên chia cho thời gian: $(%s) : %s = -%s\\text{ m/phút}$." % (delta1, t1, v1)),
        ("Trung bình mỗi phút từ $B$ đến $C$, tàu nổi lên $%s\\text{ m}$" % (v2 + 3),
         "Sai vì độ biến thiên từ $B$ lên $C$ là $+%s\\text{ m}$ trong $%s$ phút, nên tốc độ nổi là $%s : %s = %s\\text{ m/phút}$." % (delta2, t2, delta2, t2, v2))
    ]
    list_vd = [
        ("\\True Trong giai đoạn nổi lên từ $B$ đến $C$, tốc độ thay đổi độ cao mỗi phút là $+%s\\text{ m/phút}$" % v2,
         "Ta có $(-%s - (-%s)) : %s = %s : %s = %s\\text{ m/phút}$." % (h3, h2, t2, delta2, t2, v2)),
        ("Nếu giữ nguyên tốc độ nổi lên như từ $B$ đến $C$ thì từ $C$ cần thêm đúng $%s$ phút để lên tới mực nước biển" % (h3 // v2 + 2),
         "Sai vì độ sâu ở $C$ là $%s\\text{ m}$, chia cho $%s$ khác với giá trị đó." % (h3, v2))
    ]
    list_vdc = [
        ("\\True Độ chênh lệch tốc độ thay đổi độ cao giữa giai đoạn lặn và giai đoạn nổi là $%s\\text{ m/phút}$" % (v2 - (-v1)),
         "Ta có $%s - (-%s) = %s\\text{ m/phút}$ (hoặc hiệu hai giá trị bằng $%s$)." % (v2, v1, v2 + v1, v2 + v1)),
        ("Tổng thời gian tàu đi từ $A$ qua $B$ đến $C$ là $%s$ phút" % (t1 + t2 + 2),
         "Sai vì tổng thời gian là $%s + %s = %s$ phút." % (t1, t2, t1 + t2))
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
