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

def bt_dang18_p2_b4_c9_ds6(self):
    while True:
        # 6 months T1..T6: cooler winter (T1-T3) -> hotter summer (T4-T6)
        f_ceil = [random.randint(6, 14), random.randint(4, 12), random.randint(10, 18), random.randint(20, 28), random.randint(34, 44), random.randint(38, 48)]
        f_stand = [random.randint(12, 20), random.randint(10, 18), random.randint(14, 22), random.randint(30, 42), random.randint(44, 54), random.randint(42, 52)]
        q1 = sum(f_ceil[:3]) + sum(f_stand[:3])
        q2 = sum(f_ceil[3:]) + sum(f_stand[3:])
        if sum(f_stand) > sum(f_ceil) and len(set(f_ceil)) == 6 and len(set(f_stand)) == 6 and q2 > 2 * q1:
            break
    lbls = ['T1', 'T2', 'T3', 'T4', 'T5', 'T6']
    ticks = [0, 10, 20, 30, 40, 50, 60]
    pic = _tikz_double_bar(lbls, f_ceil, f_stand, ticks, leg1='Quạt trần', leg2='Quạt cây', x_title='Tháng', y_title='Số lượng', show_vals=True, step_x=1.12, col_w=0.35)
    noidungcauhoi = 'Biểu đồ cột kép sau thống kê số lượng quạt trần và quạt cây bán được tại một cửa hàng điện máy trong sáu tháng đầu năm:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    mx_c_i = f_ceil.index(max(f_ceil))
    p1 = (
        ('\\True Cửa hàng bán được nhiều quạt trần nhất vào tháng %s ($%d$ chiếc)' % (lbls[mx_c_i], max(f_ceil)),
         'Đúng. Trong các tháng T1--T6, số quạt trần cao nhất tại %s là $%d$ chiếc.' % (lbls[mx_c_i], max(f_ceil))),
        ('Cửa hàng bán được nhiều quạt trần nhất vào tháng T1',
         'Sai. Tháng T1 bán $%d$ chiếc, ít hơn nhiều so với tháng %s ($%d$ chiếc).' % (f_ceil[0], lbls[mx_c_i], max(f_ceil))),
    )
    p2 = (
        ('\\True Tổng số quạt cả hai loại bán được trong quý II (T4, T5, T6) là $%d$ chiếc, gấp hơn $2$ lần quý I (T1, T2, T3)' % q2,
         'Đúng. Quý I bán $%d$ chiếc, quý II bán $%d$ chiếc ($%d > 2 \\cdot %d$).' % (q1, q2, q2, q1)),
        ('Tổng số quạt bán được trong quý I nhiều hơn quý II',
         'Sai. Quý I bán $%d$ chiếc, ít hơn rất nhiều so với quý II ($%d$ chiếc).' % (q1, q2)),
    )
    p3 = (
        ('\\True Trong cả sáu tháng đầu năm, lượng quạt cây bán ra ($%d$) nhiều hơn quạt trần ($%d$)' % (sum(f_stand), sum(f_ceil)),
         'Đúng. Ở cả sáu tháng cột quạt cây đều cao hơn cột quạt trần (tổng $%d > %d$).' % (sum(f_stand), sum(f_ceil))),
        ('Trong sáu tháng đầu năm, cửa hàng bán được quạt trần nhiều hơn quạt cây',
         'Sai. Quạt cây bán được $%d$ chiếc, nhiều hơn quạt trần ($%d$ chiếc).' % (sum(f_stand), sum(f_ceil))),
    )
    tot_t5 = f_ceil[4] + f_stand[4]
    p4 = (
        ('\\True Tổng số quạt hai loại bán được trong tháng T5 là $%d$ chiếc' % tot_t5,
         'Đúng. Tháng T5 bán $%d + %d = %d$ chiếc.' % (f_ceil[4], f_stand[4], tot_t5)),
        ('Tổng số quạt hai loại bán được trong tháng T5 là $%d$ chiếc' % (tot_t5 - 10),
         'Sai. Tổng đúng của tháng T5 là $%d + %d = %d$ chiếc.' % (f_ceil[4], f_stand[4], tot_t5)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
