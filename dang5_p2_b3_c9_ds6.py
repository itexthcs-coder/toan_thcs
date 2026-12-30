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



def _tikz_hbar(labels, values, ticks, x_title='', y_title=''):
    n = len(labels)
    max_x = max(ticks)
    w_plot = 3.8
    sx = w_plot / float(max_x)
    step_y = 0.65
    bar_h = 0.34
    y_end = 0.55 + (n - 1) * step_y + 0.65
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    for t in ticks:
        xt = t * sx
        if t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (%.2f,0)--(%.2f,%.2f);' % (xt, xt, y_end - 0.2))
        lines.append('\\draw[line width=0.8pt] (%.2f,-0.06)--(%.2f,0.06);' % (xt, xt))
        lines.append('\\node[below] at (%.2f,-0.08) {$%d$};' % (xt, t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (w_plot + 0.5, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (y_end, y_title))
    for i, (lbl, v) in enumerate(zip(labels, values)):
        yc = 0.55 + i * step_y
        wv = v * sx
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (0,%.2f) rectangle (%.2f,%.2f);' % (yc - bar_h / 2.0, wv, yc + bar_h / 2.0))
        lines.append('\\node[left] at (-0.08,%.2f) {%s};' % (yc, lbl))
        lines.append('\\node[right, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (wv + 0.04, yc, v))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang5_p2_b3_c9_ds6(self):
    # Chon 4 gia tri co tong = 50 hoac 100 de % nguyen
    tot = random.choice([50, 100])
    if tot == 50:
        vals = list(random.choice([(10, 14, 16, 10), (8, 12, 18, 12), (9, 11, 20, 10)]))
        ticks = [0, 5, 10, 15, 20, 25]
    else:
        vals = list(random.choice([(18, 22, 35, 25), (20, 30, 15, 35), (16, 24, 40, 20)]))
        ticks = [0, 10, 20, 30, 40, 50]
    random.shuffle(vals)
    lbls = ['$N_1$', '$N_2$', '$N_3$', '$N_4$']
    pic = _tikz_hbar(lbls, vals, ticks, x_title='Số liệu', y_title='Nhóm')
    mx, mn = max(vals), min(vals)
    mx_lbl = lbls[vals.index(mx)]
    pct_mx = mx * 100 // tot
    noidungcauhoi = 'Cho biểu đồ thanh ngang dưới đây:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Thanh dài nhất ứng với nhóm %s (giá trị $%d$)' % (mx_lbl, mx),
         'Đúng. Nhóm %s có thanh nằm ngang dài nhất ứng với $%d$.' % (mx_lbl, mx)),
        ('Nhóm %s có giá trị nhỏ nhất' % mx_lbl,
         'Sai. Nhóm %s có giá trị lớn nhất ($%d$).' % (mx_lbl, mx)),
    )
    p2 = (
        ('\\True Tổng số liệu của cả bốn nhóm bằng $%d$' % tot,
         'Đúng. Tổng bốn nhóm là $%d + %d + %d + %d = %d$.' % (vals[0], vals[1], vals[2], vals[3], tot)),
        ('Tổng số liệu của cả bốn nhóm bằng $%d$' % (tot + 10),
         'Sai. Tổng đúng bằng $%d$.' % tot),
    )
    p3 = (
        ('\\True Nhóm %s chiếm đúng $%d\\%%$ tổng số liệu của cả biểu đồ' % (mx_lbl, pct_mx),
         'Đúng. Tỉ lệ phần trăm là $\\dfrac{%d}{%d} \\cdot 100\\%% = %d\\%%$.' % (mx, tot, pct_mx)),
        ('Nhóm %s chiếm $%d\\%%$ tổng số liệu của cả biểu đồ' % (mx_lbl, pct_mx + 5),
         'Sai. Tỉ lệ đúng là $\\dfrac{%d}{%d} \\cdot 100\\%% = %d\\%%$.' % (mx, tot, pct_mx)),
    )
    p4 = (
        ('\\True Hiệu giữa nhóm lớn nhất và nhóm nhỏ nhất bằng $%d$' % (mx - mn),
         'Đúng. Hiệu cần tìm là $%d - %d = %d$.' % (mx, mn, mx - mn)),
        ('Tổng của hai nhóm $N_1$ và $N_2$ bằng $%d$' % (vals[0] + vals[1] + 5),
         'Sai. Tổng $N_1 + N_2 = %d + %d = %d$.' % (vals[0], vals[1], vals[0] + vals[1])),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
