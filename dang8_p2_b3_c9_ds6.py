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



def _tikz_bar(labels, values, ticks, x_title='', y_title='', show_vals=True, q_idx=None, step_x=1.08, col_w=0.52):
    n = len(labels)
    max_y = max(ticks)
    h_plot = 3.0
    sy = h_plot / float(max_y)
    x_end = 0.75 + (n - 1) * step_x + 0.85
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    for t in ticks:
        yt = t * sy
        if t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (x_end, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (h_plot + 0.42, y_title))
    for i, (lbl, v) in enumerate(zip(labels, values)):
        xc = 0.75 + i * step_x
        hv = v * sy
        if v > 0:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, xc + col_w / 2.0, hv))
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
        if show_vals:
            lbl_top = '?' if i == q_idx else str(v)
            y_pos = hv + 0.04 if v > 0 else 0.04
            lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%s$};' % (xc, y_pos, lbl_top))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang8_p2_b3_c9_ds6(self):
    vals = random.sample(range(8, 34), 4)
    while vals[0] + vals[1] == vals[2] + vals[3]:
        vals = random.sample(range(8, 34), 4)
    s1 = vals[0] + vals[1]
    s2 = vals[2] + vals[3]
    tot = s1 + s2
    lbls = ['$A$', '$B$', '$C$', '$D$']
    ticks = [0, 10, 20, 30, 40]
    pic = _tikz_bar(lbls, vals, ticks, x_title='Đối tượng', y_title='Số lượng', show_vals=True)
    noidungcauhoi = 'Cho biểu đồ cột sau đây biểu diễn số lượng của bốn đối tượng $A, B, C, D$:\\\\\n%s\nNgười ta chia thành hai nhóm: Nhóm $I$ gồm $(A, B)$ và Nhóm $II$ gồm $(C, D)$. Xét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Tổng số lượng của Nhóm $I$ bằng $%d$ và Nhóm $II$ bằng $%d$' % (s1, s2),
         'Đúng. $A + B = %d + %d = %d$ và $C + D = %d + %d = %d$.' % (vals[0], vals[1], s1, vals[2], vals[3], s2)),
        ('Tổng số lượng của Nhóm $I$ bằng $%d$' % (s1 + 3),
         'Sai. Tổng của Nhóm $I$ là $%d + %d = %d$.' % (vals[0], vals[1], s1)),
    )
    if s1 > s2:
        p2 = (
            ('\\True Nhóm $I$ có tổng số lượng nhiều hơn Nhóm $II$ đúng $%d$ đơn vị' % (s1 - s2),
             'Đúng. $%d - %d = %d$.' % (s1, s2, s1 - s2)),
            ('Nhóm $II$ có tổng số lượng nhiều hơn Nhóm $I$',
             'Sai. Nhóm $I$ ($%d$) nhiều hơn Nhóm $II$ ($%d$).' % (s1, s2)),
        )
    else:
        p2 = (
            ('\\True Nhóm $II$ có tổng số lượng nhiều hơn Nhóm $I$ đúng $%d$ đơn vị' % (s2 - s1),
             'Đúng. $%d - %d = %d$.' % (s2, s1, s2 - s1)),
            ('Nhóm $I$ có tổng số lượng nhiều hơn Nhóm $II$',
             'Sai. Nhóm $II$ ($%d$) nhiều hơn Nhóm $I$ ($%d$).' % (s2, s1)),
        )
    p3 = (
        ('\\True Tổng số lượng của cả bốn đối tượng bằng $%d$' % tot,
         'Đúng. Tổng cộng là $%d + %d = %d$.' % (s1, s2, tot)),
        ('Tổng số lượng của cả bốn đối tượng bằng $%d$' % (tot - 5),
         'Sai. Tổng đúng bằng $%d$.' % tot),
    )
    pct1 = _fmt_dec((Decimal(s1 * 100) / Decimal(tot)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    p4 = (
        ('\\True Tỉ lệ phần trăm của Nhóm $I$ trong tổng cả bốn đối tượng (làm tròn đến hàng phần mười) là $%s\\%%$' % pct1,
         'Đúng. Tỉ lệ phần trăm của Nhóm $I$ là $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.' % (s1, tot, pct1)),
        ('Nếu chuyển bảng thành biểu đồ cột thì tổng số cột tăng từ $4$ thành $5$',
         'Sai. Số lượng đối tượng ban đầu là $4$ nên biểu đồ cột gồm đúng $4$ cột.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
