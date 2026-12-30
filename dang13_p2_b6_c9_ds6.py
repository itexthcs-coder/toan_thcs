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
def _tikz_single_bar(labels, vals, ticks, y_title='Số lần', x_title='Kết quả'):
    n = len(labels)
    h_plot = 3.0
    max_y = max(ticks)
    sy = h_plot / float(max_y)
    step_x = 1.45
    col_w = 0.64
    x_end = 0.95 + (n - 1) * step_x + 1.05
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    for t in ticks:
        yt = float(t) * sy
        if t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (x_end, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (h_plot + 0.35, y_title))
    for i, (lbl, v) in enumerate(zip(labels, vals)):
        xc = 0.95 + i * step_x
        hv = float(v) * sy
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, xc + col_w / 2.0, hv))
        lines.append('\\node[above, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%d$};' % (xc, hv + 0.04, v))
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang13_p2_b6_c9_ds6(self):
    labels = ['$A$', '$B$', '$C$', '$D$']
    while True:
        step = random.choice([5, 10])
        mults = random.sample(range(1, 7), 4)
        vals = [k * step for k in mults]
        n = sum(vals)
        if n in (40, 50, 60, 80, 100, 120, 150) or n % 10 == 0:
            break
    max_v = max(vals)
    min_v = min(vals)
    i_max = vals.index(max_v)
    i_min = vals.index(min_v)
    ticks = [k * step for k in range(7)]
    pic = _tikz_single_bar(labels, vals, ticks)
    f_max = Fraction(max_v, n)
    f_not_min = Fraction(n - min_v, n)
    s_max = '\\dfrac{%d}{%d}' % (f_max.numerator, f_max.denominator)
    s_not_min = '\\dfrac{%d}{%d}' % (f_not_min.numerator, f_not_min.denominator)
    noidungcauhoi = 'Kết quả thực hiện nhiều lần một thí nghiệm chọn ngẫu nhiên đối tượng thuộc tập $\\{A; B; C; D\\}$ được biểu diễn ở biểu đồ cột sau:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    pairs = [
        [
            ('\\True Tổng số lần thực hiện thí nghiệm là $%d$ lần' % n,
             'Đúng. Cộng số lần của bốn cột: $%d + %d + %d + %d = %d$.' % (vals[0], vals[1], vals[2], vals[3], n)),
            ('Tổng số lần thực hiện thí nghiệm là $%d$ lần' % (n + step),
             'Sai. Tổng đúng là $%d$.' % n),
        ],
        [
            ('\\True Kết quả có xác suất thực nghiệm cao nhất là %s với giá trị $%s$' % (labels[i_max], s_max),
             'Đúng. Cột %s cao nhất ($%d$ lần), xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s$.' % (labels[i_max], max_v, max_v, n, s_max)),
            ('Kết quả có xác suất thực nghiệm cao nhất là %s' % labels[i_min],
             'Sai. Cột %s thấp nhất ($%d$ lần); cao nhất là %s.' % (labels[i_min], min_v, labels[i_max])),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Không thu được kết quả %s” là $%s$' % (labels[i_min], s_not_min),
             'Đúng. Số lần khác %s là $%d - %d = %d$, xác suất là $\\dfrac{%d}{%d} = %s$.' % (labels[i_min], n, min_v, n - min_v, n - min_v, n, s_not_min)),
            ('Xác suất thực nghiệm của sự kiện “Không thu được kết quả %s” là $\\dfrac{%d}{%d}$' % (labels[i_min], min_v, n),
             'Sai. Phải lấy $1 - \\dfrac{%d}{%d} = %s$.' % (min_v, n, s_not_min)),
        ],
        [
            ('\\True Hiệu số lần xuất hiện giữa kết quả nhiều nhất và ít nhất bằng $%d$ lần' % (max_v - min_v),
             'Đúng. $%d - %d = %d$.' % (max_v, min_v, max_v - min_v)),
            ('Hiệu số lần xuất hiện giữa kết quả nhiều nhất và ít nhất bằng $%d$ lần' % (max_v - min_v + step),
             'Sai. Hiệu đúng là $%d - %d = %d$.' % (max_v, min_v, max_v - min_v)),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
