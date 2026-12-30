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


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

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


def _tikz_double_bar(labels, v1, v2, ticks, leg1='Dãy $I$', leg2='Dãy $II$', x_title='', y_title='', show_vals=True, q_pos=None, step_x=1.45, col_w=0.42, base=None):
    n = len(labels)
    h_plot = 3.0
    if base is None:
        max_y = max(ticks)
        sy = h_plot / float(max_y)
        y_func = lambda val: float(val) * sy
    else:
        step = ticks[1] - ticks[0]
        n_steps = len(ticks) - 1
        dy = h_plot / float(n_steps + 1)
        y_func = lambda val: dy + (float(val) - float(base)) / float(step) * dy
    x_end = 0.95 + (n - 1) * step_x + 1.05
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    if base is not None:
        lines.append('\\draw[line width=0.8pt] (-0.06,0)--(0.06,0);')
        lines.append('\\node[left] at (-0.08,0) {$0$};')
    for t in ticks:
        yt = y_func(t)
        if t > 0 or base is not None:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lbl_t = _fmt_dec(Decimal(str(t))) if isinstance(t, float) or isinstance(t, Decimal) else str(t)
        lines.append('\\node[left] at (-0.08,%.2f) {$%s$};' % (yt, lbl_t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (x_end, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (h_plot + 0.40, y_title))
    # Legend horizontally at top right
    lx1 = max(1.55, x_end - 3.35)
    ly = h_plot + 0.45
    lines.append('\\filldraw[fill=white, draw=black, line width=0.9pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (lx1, ly, lx1 + 0.24, ly + 0.20))
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx1 + 0.28, ly + 0.10, leg1))
    lx2 = lx1 + 1.65
    _hatch_rect(lines, lx2, ly, lx2 + 0.24, ly + 0.20)
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx2 + 0.28, ly + 0.10, leg2))
    for i, (lbl, a, b) in enumerate(zip(labels, v1, v2)):
        xc = 0.95 + i * step_x
        ha = y_func(a)
        hb = y_func(b)
        if a > 0 or base is not None:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - col_w, xc, ha))
        if b > 0 or base is not None:
            _hatch_rect(lines, xc, 0.0, xc + col_w, hb)
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
        if show_vals:
            ta = '?' if q_pos == (1, i) else (_fmt_dec(a) if isinstance(a, Decimal) else str(a))
            tb = '?' if q_pos == (2, i) else (_fmt_dec(b) if isinstance(b, Decimal) else str(b))
            lines.append('\\node[above, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%s$};' % (xc - col_w / 2.0, ha + 0.04, ta))
            lines.append('\\node[above, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%s$};' % (xc + col_w / 2.0, hb + 0.04, tb))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang7_p1_b4_c9_ds6(self):
    pattern = random.choice(['both_up', 'both_down', 'opposite'])
    base1 = random.randint(8, 13)
    base2 = random.randint(8, 13)
    s1 = random.sample(range(2, 5), 2)
    s2 = random.sample(range(2, 5), 2)
    if pattern == 'both_up':
        v1 = [base1, base1 + s1[0], base1 + s1[0] + s1[1]]
        v2 = [base2, base2 + s2[0], base2 + s2[0] + s2[1]]
        da = 'Cả dãy $I$ và dãy $II$ đều có xu hướng tăng dần'
        ds = [
            'Cả dãy $I$ và dãy $II$ đều có xu hướng giảm dần',
            'Dãy $I$ tăng dần còn dãy $II$ giảm dần',
            'Dãy $I$ giảm dần còn dãy $II$ tăng dần',
        ]
        lg = 'Từ $M_1$ đến $M_3$, các cột của dãy $I$ ($%d < %d < %d$) và dãy $II$ ($%d < %d < %d$) đều cao dần lên, nên cả hai dãy đều có xu hướng tăng dần.' % (v1[0], v1[1], v1[2], v2[0], v2[1], v2[2])
    elif pattern == 'both_down':
        v1 = [base1 + s1[0] + s1[1], base1 + s1[1], base1]
        v2 = [base2 + s2[0] + s2[1], base2 + s2[1], base2]
        da = 'Cả dãy $I$ và dãy $II$ đều có xu hướng giảm dần'
        ds = [
            'Cả dãy $I$ và dãy $II$ đều có xu hướng tăng dần',
            'Dãy $I$ tăng dần còn dãy $II$ giảm dần',
            'Dãy $I$ giảm dần còn dãy $II$ tăng dần',
        ]
        lg = 'Từ $M_1$ đến $M_3$, các cột của dãy $I$ ($%d > %d > %d$) và dãy $II$ ($%d > %d > %d$) đều thấp dần đi, nên cả hai dãy đều có xu hướng giảm dần.' % (v1[0], v1[1], v1[2], v2[0], v2[1], v2[2])
    else:
        v1 = [base1, base1 + s1[0], base1 + s1[0] + s1[1]]
        v2 = [base2 + s2[0] + s2[1], base2 + s2[1], base2]
        da = 'Dãy $I$ có xu hướng tăng dần còn dãy $II$ có xu hướng giảm dần'
        ds = [
            'Cả dãy $I$ và dãy $II$ đều có xu hướng tăng dần',
            'Cả dãy $I$ và dãy $II$ đều có xu hướng giảm dần',
            'Dãy $I$ giảm dần còn dãy $II$ tăng dần',
        ]
        lg = 'Từ $M_1$ đến $M_3$, dãy $I$ tăng ($%d < %d < %d$) trong khi dãy $II$ giảm ($%d > %d > %d$).' % (v1[0], v1[1], v1[2], v2[0], v2[1], v2[2])
    lbls = ['$M_1$', '$M_2$', '$M_3$']
    max_v = max(v1 + v2)
    top_t = ((max_v + 4) // 5 + 1) * 5
    ticks = [5 * k for k in range(top_t // 5 + 1)]
    pic = _tikz_double_bar(lbls, v1, v2, ticks, x_title='Mốc', y_title='Giá trị', show_vals=True, step_x=1.55)
    noidungcauhoi = 'Quan sát biểu đồ cột kép sau qua ba mốc $M_1, M_2, M_3$:\\\\\n%s\nNhận xét nào sau đây mô tả đúng xu hướng biến đổi của hai dãy số liệu từ $M_1$ đến $M_3$?' % pic
    return _p1_wrap(noidungcauhoi, da, ds, lg)
