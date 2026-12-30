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


def bt_dang14_p2_b3_c9_ds6(self):
    b1 = random.choice([10, 20])
    b2, b3, b4 = b1 + 10, b1 + 20, b1 + 30
    c1 = random.randint(3, 6)
    c2 = random.randint(4, 7)
    c3 = random.randint(4, 7)
    c4 = 20 - c1 - c2 - c3
    while c4 < 2:
        c2 -= 1
        c4 = 20 - c1 - c2 - c3
    lbls = ['N1', 'N2', 'N3', 'N4']
    vals = [c1, c2, c3, c4]
    ticks = [0, 2, 4, 6, 8, 10]
    pic = _tikz_bar(lbls, vals, ticks, x_title='Nhóm', y_title='Số lượng', show_vals=True)
    mx = max(vals)
    mn = min(vals)
    mx_l = lbls[vals.index(mx)]
    noidungcauhoi = (
        'Một dãy gồm $20$ số tự nhiên được phân loại thành bốn nhóm theo khoảng giá trị: N1 ($[%d;%d)$), N2 ($[%d;%d)$), N3 ($[%d;%d)$), N4 ($\\ge %d$) và biểu diễn bằng biểu đồ cột sau:\\\\\n%s\n'
        'Xét tính đúng sai của các khẳng định sau:'
    ) % (b1, b2, b2, b3, b3, b4, b4, pic)
    p1 = (
        ('\\True Có tất cả $%d$ số trong dãy có giá trị từ $%d$ trở lên (gồm nhóm N3 và N4)' % (c3 + c4, b3),
         'Đúng. Số lượng thuộc N3 và N4 là $%d + %d = %d$.' % (c3, c4, c3 + c4)),
        ('Có tất cả $%d$ số trong dãy có giá trị từ $%d$ trở lên' % (c3 + c4 + 2, b3),
         'Sai. Số lượng đúng là $%d + %d = %d$.' % (c3, c4, c3 + c4)),
    )
    p2 = (
        ('\\True Nhóm %s có số lượng nhiều nhất (chiếm $%d\\%%$ tổng số lượng)' % (mx_l, mx * 5),
         'Đúng. Nhóm %s có $%d$ số, chiếm $\\dfrac{%d}{20} \\cdot 100\\%% = %d\\%%$.' % (mx_l, mx, mx, mx * 5)),
        ('Nhóm %s có số lượng ít nhất' % mx_l,
         'Sai. Nhóm %s có số lượng nhiều nhất ($%d$ số).' % (mx_l, mx)),
    )
    p3 = (
        ('\\True Số lượng các số nhỏ hơn $%d$ trong dãy bằng $%d$' % (b3, c1 + c2),
         'Đúng. Gồm hai nhóm N1 và N2, có $%d + %d = %d$ số.' % (c1, c2, c1 + c2)),
        ('Số lượng các số nhỏ hơn $%d$ trong dãy bằng $%d$' % (b3, c1),
         'Sai. Còn phải cộng thêm nhóm N2 ($%d$ số), tổng là $%d$.' % (c2, c1 + c2)),
    )
    p4 = (
        ('\\True Hiệu giữa nhóm có nhiều số nhất và nhóm có ít số nhất bằng $%d$' % (mx - mn),
         'Đúng. Hiệu cần tìm là $%d - %d = %d$.' % (mx, mn, mx - mn)),
        ('Tổng số lượng của cả bốn cột trên biểu đồ bằng $18$',
         'Sai. Tổng cả bốn cột là $%d + %d + %d + %d = 20$.' % (c1, c2, c3, c4)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
