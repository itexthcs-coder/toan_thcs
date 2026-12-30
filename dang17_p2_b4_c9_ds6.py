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

def bt_dang17_p2_b4_c9_ds6(self):
    countries = ['Nước $A$', 'Nước $B$', 'Nước $C$', 'Nước $D$']
    base = 145
    ticks = [145, 150, 155, 160, 165, 170, 175]
    while True:
        men = [
            Decimal('162') + Decimal(random.choice([1, 3, 5])) / Decimal(10),
            Decimal('171') + Decimal(random.choice([0, 2, 4])) / Decimal(10),
            Decimal('173') + Decimal(random.choice([0, 2, 5])) / Decimal(10),
            Decimal('169') + Decimal(random.choice([2, 6, 8])) / Decimal(10),
        ]
        women = [
            Decimal('152') + Decimal(random.choice([2, 4, 6])) / Decimal(10),
            Decimal('160') + Decimal(random.choice([0, 2, 5])) / Decimal(10),
            Decimal('158') + Decimal(random.choice([0, 2, 4])) / Decimal(10),
            Decimal('157') + Decimal(random.choice([2, 4, 6])) / Decimal(10),
        ]
        diffs = [m - w for m, w in zip(men, women)]
        if len(set(diffs)) == 4 and max(men) == men[2] and min(women) == women[0]:
            break
    pic = _tikz_double_bar(countries, men, women, ticks, leg1='Nam', leg2='Nữ', x_title='Quốc gia', y_title='Chiều cao (cm)', show_vals=True, step_x=1.62, col_w=0.45, base=base)
    noidungcauhoi = 'Biểu đồ cột kép dưới đây ghi nhận chiều cao trung bình (cm) của nam và nữ tại bốn quốc gia $A, B, C, D$ (trục đứng thu gọn đoạn $0$--$145$):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Chiều cao trung bình của nam cao nhất ở Nước $C$ ($%s\\text{ cm}$), còn của nữ thấp nhất ở Nước $A$ ($%s\\text{ cm}$)' % (_fmt_dec(men[2]), _fmt_dec(women[0])),
         'Đúng. Nam cao nhất là $%s\\text{ cm}$ tại Nước $C$; nữ thấp nhất là $%s\\text{ cm}$ tại Nước $A$.' % (_fmt_dec(men[2]), _fmt_dec(women[0]))),
        ('Chiều cao trung bình của nữ cao nhất ở Nước $C$',
         'Sai. Nữ cao nhất là $%s\\text{ cm}$ ở Nước $B$, còn Nước $C$ là $%s\\text{ cm}$.' % (_fmt_dec(women[1]), _fmt_dec(women[2]))),
    )
    idx_d = diffs.index(max(diffs))
    p2 = (
        ('\\True Sự chênh lệch chiều cao giữa nam và nữ lớn nhất tại %s (bằng $%s\\text{ cm}$)' % (countries[idx_d], _fmt_dec(max(diffs))),
         'Đúng. Độ chênh lệch nam--nữ tại $A, B, C, D$ lần lượt là %s; lớn nhất tại %s bằng $%s\\text{ cm}$.' % (', '.join('$%s$' % _fmt_dec(x) for x in diffs), countries[idx_d], _fmt_dec(max(diffs)))),
        ('Sự chênh lệch chiều cao giữa nam và nữ lớn nhất tại Nước $A$',
         'Sai. Chênh lệch tại Nước $A$ là $%s\\text{ cm}$, còn tại %s là $%s\\text{ cm}$.' % (_fmt_dec(diffs[0]), countries[idx_d], _fmt_dec(max(diffs)))),
    )
    avg_w = (sum(women) / Decimal(4)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    op_w = '=' if (sum(women) * 10) % 4 == 0 else '\\approx'
    p3 = (
        ('\\True Trung bình cộng chiều cao nữ của bốn nước là $%s\\text{ cm}$ (làm tròn đến hàng phần mười)' % _fmt_dec(avg_w),
         'Đúng. Tổng bốn số là $%s$, chia $4$ (%s $%s\\text{ cm}$).' % (_fmt_dec(sum(women)), 'bằng' if op_w == '=' else 'xấp xỉ', _fmt_dec(avg_w))),
        ('Trung bình cộng chiều cao nữ của bốn nước bằng $%s\\text{ cm}$' % _fmt_dec(avg_w + Decimal('3.0')),
         'Sai. Giá trị đúng là $%s\\text{ cm}$.' % _fmt_dec(avg_w)),
    )
    p4 = (
        ('\\True Ở cả bốn quốc gia, chiều cao trung bình của nam đều lớn hơn của nữ trên $9\\text{ cm}$',
         'Đúng. Cả bốn độ chênh lệch (%s) đều lớn hơn $9\\text{ cm}$.' % (', '.join('$%s$' % _fmt_dec(x) for x in diffs))),
        ('Có ít nhất một quốc gia trong biểu đồ mà chiều cao trung bình của nữ lớn hơn của nam',
         'Sai. Ở cả bốn quốc gia, cột của nam đều cao hơn cột của nữ.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
