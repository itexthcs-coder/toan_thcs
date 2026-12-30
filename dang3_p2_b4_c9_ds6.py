import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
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
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')

def _hatch_rect(lines, x1, y1, x2, y2):
    lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (x1, y1, x2, y2))
    lines.append('\\begin{scope}')
    lines.append('\\clip (%.2f,%.2f) rectangle (%.2f,%.2f);' % (x1, y1, x2, y2))
    w = x2 - x1
    h = y2 - y1
    d = 0.0
    while d < w + h + 0.14:
        lines.append('\\draw[line width=0.55pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x1 + d, y1, x1 + d - h, y1 + h))
        d += 0.13
    lines.append('\\end{scope}')


def _tikz_double_hbar(labels, v1, v2, ticks, leg1='Dãy $I$', leg2='Dãy $II$', x_title='', y_title=''):
    n = len(labels)
    max_x = max(ticks)
    w_plot = 3.8
    sx = w_plot / float(max_x)
    step_y = 0.90
    bar_h = 0.28
    y_end = 0.70 + (n - 1) * step_y + 0.70
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    for t in ticks:
        xt = t * sx
        if t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (%.2f,0)--(%.2f,%.2f);' % (xt, xt, y_end - 0.15))
        lines.append('\\draw[line width=0.8pt] (%.2f,-0.06)--(%.2f,0.06);' % (xt, xt))
        lines.append('\\node[below] at (%.2f,-0.08) {$%d$};' % (xt, t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (w_plot + 0.55, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (y_end, y_title))
    lx1 = 1.45
    ly = y_end + 0.05
    lines.append('\\filldraw[fill=white, draw=black, line width=0.9pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (lx1, ly, lx1 + 0.24, ly + 0.20))
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx1 + 0.28, ly + 0.10, leg1))
    lx2 = lx1 + 1.65
    _hatch_rect(lines, lx2, ly, lx2 + 0.24, ly + 0.20)
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx2 + 0.28, ly + 0.10, leg2))
    for i, (lbl, a, b) in enumerate(zip(labels, v1, v2)):
        yc = 0.70 + i * step_y
        wa = a * sx
        wb = b * sx
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (0,%.2f) rectangle (%.2f,%.2f);' % (yc, wa, yc + bar_h))
        _hatch_rect(lines, 0.0, yc - bar_h, wb, yc)
        lines.append('\\node[left] at (-0.08,%.2f) {%s};' % (yc, lbl))
        lines.append('\\node[right, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%d$};' % (wa + 0.05, yc + bar_h / 2.0, a))
        lines.append('\\node[right, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%d$};' % (wb + 0.05, yc - bar_h / 2.0, b))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang3_p2_b4_c9_ds6(self):
    while True:
        v1 = random.sample(range(5, 23), 4)
        v2 = random.sample(range(5, 23), 4)
        if v1[1] + v2[1] in [20, 25] and sum(v1) != sum(v2) and len(set(v1 + v2)) >= 6:
            break
    lbls = ['$A$', '$B$', '$C$', '$D$']
    ticks = [0, 5, 10, 15, 20, 25]
    pic = _tikz_double_hbar(lbls, v1, v2, ticks, x_title='Giá trị', y_title='Nhóm')
    noidungcauhoi = 'Quan sát biểu đồ thanh ngang kép dưới đây:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Tại nhóm $A$, hiệu giá trị $|I - II|$ bằng $%d$' % abs(v1[0] - v2[0]),
         'Đúng. Tại $A$, dãy $I$ bằng $%d$ và dãy $II$ bằng $%d$, hiệu là $|%d - %d| = %d$.' % (v1[0], v2[0], v1[0], v2[0], abs(v1[0] - v2[0]))),
        ('Tại nhóm $A$, hiệu giá trị $|I - II|$ bằng $%d$' % (abs(v1[0] - v2[0]) + 3),
         'Sai. Hiệu đúng tại $A$ là $|%d - %d| = %d$.' % (v1[0], v2[0], abs(v1[0] - v2[0]))),
    )
    tot_b = v1[1] + v2[1]
    pct_b = v1[1] * 100 // tot_b
    p2 = (
        ('\\True Tại nhóm $B$, dãy $I$ chiếm $%d\\%%$ tổng hai dãy của nhóm đó' % pct_b,
         'Đúng. Tổng tại $B$ là $%d + %d = %d$, tỉ lệ dãy $I$ là $\\dfrac{%d}{%d} \\cdot 100\\%% = %d\\%%$.' % (v1[1], v2[1], tot_b, v1[1], tot_b, pct_b)),
        ('Tại nhóm $B$, dãy $I$ chiếm $%d\\%%$ tổng hai dãy của nhóm đó' % (pct_b + 8),
         'Sai. Tỉ lệ đúng là $\\dfrac{%d}{%d} \\cdot 100\\%% = %d\\%%$.' % (v1[1], tot_b, pct_b)),
    )
    s1 = sum(v1)
    p3 = (
        ('\\True Tổng tất cả bốn giá trị của dãy $I$ bằng $%d$' % s1,
         'Đúng. Tổng dãy $I$ là $%d + %d + %d + %d = %d$.' % (v1[0], v1[1], v1[2], v1[3], s1)),
        ('Tổng tất cả bốn giá trị của dãy $I$ bằng $%d$' % (s1 + 5),
         'Sai. Tổng đúng của dãy $I$ là $%d$.' % s1),
    )
    n_gt = sum(1 for a, b in zip(v1, v2) if a > b)
    bad_n = (n_gt + 1) % 5
    p4 = (
        ('\\True Có đúng $%d$ nhóm mà giá trị của dãy $I$ lớn hơn dãy $II$' % n_gt,
         'Đúng. Các nhóm có dãy $I > II$ đếm được là $%d$ nhóm.' % n_gt),
        ('Có đúng $%d$ nhóm mà giá trị của dãy $I$ lớn hơn dãy $II$' % bad_n,
         'Sai. Đếm trực tiếp chỉ có $%d$ nhóm thỏa $I > II$.' % n_gt),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
