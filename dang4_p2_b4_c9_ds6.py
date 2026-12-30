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


def _tikz_double_bar(labels, v1, v2, ticks, leg1='Dãy $I$', leg2='Dãy $II$', x_title='', y_title='', show_vals=True, q_positions=None, step_x=1.45, col_w=0.42, base=None, scale=1.0, wrap_center=True):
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
    lines = []
    if wrap_center:
        lines.append('\\begin{center}')
    lines.append('\\begin{tikzpicture}[scale=%.2f, font=\\footnotesize, line join=round, line cap=round, >=stealth]' % scale)
    if base is not None:
        lines.append('\\draw[line width=0.8pt] (-0.06,0)--(0.06,0);')
        lines.append('\\node[left] at (-0.08,0) {$0$};')
    for t in ticks:
        yt = y_func(t)
        if float(t) > 0 or base is not None:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lbl_t = _fmt_dec(Decimal(str(t))) if isinstance(t, (float, Decimal)) else str(t)
        lines.append('\\node[left] at (-0.08,%.2f) {$%s$};' % (yt, lbl_t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (x_end, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (h_plot + 0.40, y_title))
    leg_step = 2.15 if len(leg1) >= 6 else 1.75
    lx1 = max(1.05, x_end - (leg_step + 1.85))
    ly = h_plot + 0.45
    lines.append('\\filldraw[fill=white, draw=black, line width=0.9pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (lx1, ly, lx1 + 0.24, ly + 0.20))
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx1 + 0.28, ly + 0.10, leg1))
    lx2 = lx1 + leg_step
    _hatch_rect(lines, lx2, ly, lx2 + 0.24, ly + 0.20)
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx2 + 0.28, ly + 0.10, leg2))
    qset = set(q_positions) if q_positions else set()
    for i, (lbl, a, b) in enumerate(zip(labels, v1, v2)):
        xc = 0.95 + i * step_x
        ha = y_func(a)
        hb = y_func(b)
        if float(a) > 0 or base is not None:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - col_w, xc, ha))
        if float(b) > 0 or base is not None:
            _hatch_rect(lines, xc, 0.0, xc + col_w, hb)
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
        if show_vals:
            ta = '?' if (1, i) in qset else (_fmt_dec(a) if isinstance(a, Decimal) else str(a))
            tb = '?' if (2, i) in qset else (_fmt_dec(b) if isinstance(b, Decimal) else str(b))
            ya = (ha + 0.04) if (float(a) > 0 or base is not None) else 0.04
            yb = (hb + 0.04) if (float(b) > 0 or base is not None) else 0.04
            lines.append('\\node[above, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%s$};' % (xc - col_w / 2.0, ya, ta))
            lines.append('\\node[above, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%s$};' % (xc + col_w / 2.0, yb, tb))
    lines.append('\\end{tikzpicture}')
    if wrap_center:
        lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang4_p2_b4_c9_ds6(self):
    while True:
        b1 = random.randint(15, 22)
        d1 = random.sample(range(3, 8), 3)
        v1 = [b1, b1 + d1[0], b1 + d1[0] + d1[1], b1 + d1[0] + d1[1] + d1[2]]
        b2 = random.randint(28, 38)
        d2 = random.sample(range(3, 7), 3)
        v2 = [b2, b2 - d2[0], b2 - d2[0] - d2[1], b2 - d2[0] - d2[1] - d2[2]]
        if max(v1) <= 45 and min(v2) >= 8 and len(set(d1)) == 3 and abs(v1[3] - v1[0]) != abs(v2[0] - v2[3]):
            break
    lbls = ['$M_1$', '$M_2$', '$M_3$', '$M_4$']
    ticks = [0, 10, 20, 30, 40, 50]
    pic = _tikz_double_bar(lbls, v1, v2, ticks, x_title='Mốc', y_title='Giá trị', show_vals=True)
    noidungcauhoi = 'Biểu đồ cột kép dưới đây theo dõi hai dãy số liệu qua bốn mốc $M_1, M_2, M_3, M_4$:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Từ $M_1$ đến $M_4$, dãy $I$ có xu hướng tăng liên tục còn dãy $II$ giảm liên tục',
         'Đúng. Dãy $I$ tăng ($%d < %d < %d < %d$), dãy $II$ giảm ($%d > %d > %d > %d$).' % (v1[0], v1[1], v1[2], v1[3], v2[0], v2[1], v2[2], v2[3])),
        ('Cả hai dãy $I$ và $II$ đều có xu hướng giảm dần từ $M_1$ đến $M_4$',
         'Sai. Dãy $I$ tăng dần từ $%d$ lên $%d$, chỉ có dãy $II$ giảm dần.' % (v1[0], v1[3])),
    )
    inc1 = v1[3] - v1[0]
    dec2 = v2[0] - v2[3]
    p2 = (
        ('\\True Mức tăng của dãy $I$ từ $M_1$ đến $M_4$ bằng $%d$' % inc1,
         'Đúng. Dãy $I$ tăng $%d - %d = %d$.' % (v1[3], v1[0], inc1)),
        ('Mức giảm của dãy $II$ từ $M_1$ đến $M_4$ bằng $%d$' % (dec2 + 4),
         'Sai. Dãy $II$ giảm $%d - %d = %d$.' % (v2[0], v2[3], dec2)),
    )
    idx_max_step = d1.index(max(d1))
    bad_idx = (idx_max_step + 1) % 3
    p3 = (
        ('\\True Trong dãy $I$, bước tăng lớn nhất xảy ra giữa %s và %s (tăng $%d$)' % (lbls[idx_max_step], lbls[idx_max_step + 1], max(d1)),
         'Đúng. Các mức tăng liên tiếp của dãy $I$ là $%d, %d, %d$; lớn nhất bằng $%d$ từ %s sang %s.' % (d1[0], d1[1], d1[2], max(d1), lbls[idx_max_step], lbls[idx_max_step + 1])),
        ('Trong dãy $I$, bước tăng lớn nhất xảy ra giữa %s và %s' % (lbls[bad_idx], lbls[bad_idx + 1]),
         'Sai. Bước tăng giữa %s và %s là $%d$, nhỏ hơn bước lớn nhất bằng $%d$.' % (lbls[bad_idx], lbls[bad_idx + 1], d1[bad_idx], max(d1))),
    )
    tot_diff = (v1[0] + v1[1] + v1[2] + v1[3]) - (v2[0] + v2[1] + v2[2] + v2[3])
    s1, s2 = sum(v1), sum(v2)
    p4 = (
        ('\\True Tổng bốn mốc của dãy $I$ trừ tổng bốn mốc của dãy $II$ bằng $%d$' % tot_diff,
         'Đúng. Tổng dãy $I$ là $%d$, tổng dãy $II$ là $%d$, hiệu bằng $%d - %d = %d$.' % (s1, s2, s1, s2, tot_diff)),
        ('Tổng bốn mốc của dãy $I$ luôn bằng tổng bốn mốc của dãy $II$',
         'Sai. Tổng dãy $I$ bằng $%d$, tổng dãy $II$ bằng $%d$, hai tổng khác nhau.' % (s1, s2)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
