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

def bt_dang5_p2_b4_c9_ds6(self):
    base = random.choice([140, 150])
    ticks = [base + 5 * k for k in range(6)]
    while True:
        r1 = random.sample([base + 3, base + 8, base + 14, base + 19, base + 23], 3)
        r2 = random.sample([base + 2, base + 7, base + 12, base + 17, base + 22], 3)
        dec1 = [Decimal(v) + Decimal(random.choice([2, 4, 6, 8])) / Decimal(10) for v in r1]
        dec2 = [Decimal(v) + Decimal(random.choice([1, 3, 5, 7])) / Decimal(10) for v in r2]
        diffs = [abs(a - b) for a, b in zip(dec1, dec2)]
        if all(abs(a - b) >= Decimal('4.0') for a, b in zip(dec1, dec2)) and len(set(diffs)) == 3:
            break
    lbls = ['$K_1$', '$K_2$', '$K_3$']
    pic = _tikz_double_bar(lbls, dec1, dec2, ticks, x_title='Nhóm', y_title='Giá trị', show_vals=True, step_x=1.75, col_w=0.50, base=base)
    noidungcauhoi = 'Quan sát biểu đồ cột kép có đoạn trục đứng từ $0$ đến $%d$ được thu gọn sau đây:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % (base, pic)
    s_k1 = dec1[0] + dec2[0]
    p1 = (
        ('\\True Tổng hai giá trị tại nhóm $K_1$ bằng $%s$' % _fmt_dec(s_k1),
         'Đúng. Tại $K_1$, tổng bằng $%s + %s = %s$.' % (_fmt_dec(dec1[0]), _fmt_dec(dec2[0]), _fmt_dec(s_k1))),
        ('Tổng hai giá trị tại nhóm $K_1$ bằng $%s$' % _fmt_dec(s_k1 + Decimal('1.2')),
         'Sai. Tổng đúng tại $K_1$ là $%s$.' % _fmt_dec(s_k1)),
    )
    idx_mx = diffs.index(max(diffs))
    idx_o = (idx_mx + 1) % 3
    p2 = (
        ('\\True Nhóm có độ chênh lệch giữa hai dãy lớn nhất là %s (bằng $%s$)' % (lbls[idx_mx], _fmt_dec(max(diffs))),
         'Đúng. Các độ chênh lệch là %s; lớn nhất tại %s bằng $%s$.' % (', '.join('%s: $%s$' % (lbls[k], _fmt_dec(diffs[k])) for k in range(3)), lbls[idx_mx], _fmt_dec(max(diffs)))),
        ('Nhóm có độ chênh lệch giữa hai dãy lớn nhất là %s' % lbls[idx_o],
         'Sai. Độ chênh lệch lớn nhất thuộc về %s ($%s$).' % (lbls[idx_mx], _fmt_dec(max(diffs)))),
    )
    ex1 = sum(d - Decimal(base) for d in dec1)
    p3 = (
        ('\\True Tổng phần giá trị vượt trên mốc $%d$ của cả ba cột dãy $I$ bằng $%s$' % (base, _fmt_dec(ex1)),
         'Đúng. Tổng phần vượt mốc $%d$ của dãy $I$ là $%s + %s + %s = %s$.' % (base, _fmt_dec(dec1[0] - base), _fmt_dec(dec1[1] - base), _fmt_dec(dec1[2] - base), _fmt_dec(ex1))),
        ('Tổng phần giá trị vượt trên mốc $%d$ của cả ba cột dãy $I$ bằng $%s$' % (base, _fmt_dec(ex1 + Decimal('2.5'))),
         'Sai. Tổng đúng là $%s$.' % _fmt_dec(ex1)),
    )
    p4 = (
        ('\\True Giá trị lớn nhất trong cả biểu đồ thuộc nhóm %s với $%s$' % (lbls[dec1.index(max(dec1))] if max(dec1) > max(dec2) else lbls[dec2.index(max(dec2))], _fmt_dec(max(dec1 + dec2))),
         'Đúng. Số lớn nhất toàn biểu đồ là $%s$.' % _fmt_dec(max(dec1 + dec2))),
        ('Mọi cột trong dãy $I$ đều nhỏ hơn mọi cột trong dãy $II$',
         'Sai. Đối chiếu các cặp giá trị dễ thấy không có chuyện mọi cột dãy $I$ đều nhỏ hơn mọi cột dãy $II$.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
