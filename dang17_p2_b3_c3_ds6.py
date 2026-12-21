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

def bt_dang17_p2_b3_c3_ds6(self):
    d1 = random.randint(15, 30)
    d2 = random.randint(25, 45)
    d3 = random.randint(8, 18)
    d4 = random.randint(10, 22)
    d5 = random.randint(18, 32)
    d6 = random.randint(5, 14)
    pos_an = d1 - (d2 - d3)
    pos_binh = d4 - (d5 + d6)
    dist = abs(pos_an - pos_binh)

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt, ->] (-3.2,0)--(3.2,0);\n"
        "\\draw[line width=1pt] (0,-0.1)--(0,0.1);\n"
        "\\fill (0,0) circle (1pt) node[below] {$O$ ($0$)};\n"
        "\\node[above] at (-2.4,0.1) {Chiều âm};\n"
        "\\node[above] at (2.4,0.1) {Chiều dương};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )
    noidungcauhoi = (
        "Trên một trục số nằm ngang (chiều dương hướng từ trái sang phải, như hình vẽ), An và Bình cùng xuất phát từ gốc $O$.\n"
        + tikz +
        "Tọa độ điểm dừng của An là $A = %s - (%s - %s)$ và tọa độ điểm dừng của Bình là $B = %s - (%s + %s)$."
        % (d1, d2, d3, d4, d5, d6)
    )
    list_nb = [
        ("\\True Áp dụng quy tắc dấu ngoặc, tọa độ của An là $A = %s - %s + %s$" % (d1, d2, d3),
         "Bỏ dấu ngoặc có dấu $-$ phía trước: $%s - (%s - %s) = %s - %s + %s$." % (d1, d2, d3, d1, d2, d3)),
        ("Áp dụng quy tắc dấu ngoặc, tọa độ của Bình là $B = %s - %s + %s$" % (d4, d5, d6),
         "Sai vì $%s - (%s + %s) = %s - %s - %s$." % (d4, d5, d6, d4, d5, d6))
    ]
    list_th = [
        ("\\True Bình dừng tại điểm có tọa độ $B = %s$" % pos_binh,
         "Ta có $B = %s - (%s + %s) = %s - %s = %s$." % (d4, d5, d6, d4, d5 + d6, pos_binh)),
        ("An dừng tại điểm có tọa độ $A = %s$" % (d1 - d2 - d3),
         "Sai vì $A = %s - %s + %s = %s$." % (d1, d2, d3, pos_an))
    ]
    an_side = ("\\True Điểm dừng của An cách gốc $O$ một khoảng $%s$ đơn vị về phía %s" % (abs(pos_an), "phải" if pos_an > 0 else ("trái" if pos_an < 0 else "gốc")),
               "Vì $A = %s$ nên điểm dừng của An cách $O$ một khoảng $%s$ đơn vị." % (pos_an, abs(pos_an)))
    an_side_false = ("Điểm dừng của An luôn nằm bên phải gốc $O$ với tọa độ $%s$" % (abs(pos_an) + 5),
                     "Sai vì tọa độ đúng của An là $A = %s$." % pos_an)
    if pos_an == 0:
        an_side = ("\\True An dừng lại đúng tại gốc $O$", "Vì $A = 0$ nên An dừng tại gốc $O$.")
    list_vd = [an_side, an_side_false]
    list_vdc = [
        ("\\True Khoảng cách giữa hai điểm dừng của An và Bình trên trục số là $%s$ đơn vị" % dist,
         "Khoảng cách giữa $A = %s$ và $B = %s$ là $%s - (%s) = %s$ (hoặc hiệu giữa số lớn và số bé bằng $%s$)." % (pos_an, pos_binh, max(pos_an, pos_binh), min(pos_an, pos_binh), dist, dist)),
        ("Bình ở gần chiều dương hơn An",
         "Sai vì $B = %s < %s = A$." % (pos_binh, pos_an) if pos_binh < pos_an else "Sai vì thực tế $B = %s$ (kiểm tra lại dấu)." % pos_binh)
    ]
    if pos_binh >= pos_an:
        list_vdc[1] = ("Khoảng cách giữa An và Bình nhỏ hơn $5$ đơn vị", "Sai vì khoảng cách là $%s$ đơn vị." % dist)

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
