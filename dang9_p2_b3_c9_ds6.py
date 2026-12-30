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


def bt_dang9_p2_b3_c9_ds6(self):
    vals = random.sample(range(16, 46, 2), 4)
    while sum(vals) % 4 != 0:
        vals[3] += 2
        if len(set(vals)) < 4:
            vals = random.sample(range(16, 46, 2), 4)
    avg = sum(vals) // 4
    q_idx = random.randint(0, 3)
    ans = vals[q_idx]
    lbls = ['$A$', '$B$', '$C$', '$D$']
    ticks = [0, 10, 20, 30, 40, 50]
    pic = _tikz_bar(lbls, vals, ticks, x_title='Nhóm', y_title='Giá trị', show_vals=True, q_idx=q_idx)
    mx = max(vals)
    noidungcauhoi = 'Biểu đồ cột dưới đây có trung bình cộng của cả bốn nhóm bằng $%d$, trong đó số liệu của nhóm %s bị che bởi dấu ``?\'\':\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % (avg, lbls[q_idx], pic)
    p1 = (
        ('\\True Tổng giá trị của cả bốn nhóm bằng $%d$' % sum(vals),
         'Đúng. Tổng bốn nhóm là $4 \\cdot %d = %d$.' % (avg, sum(vals))),
        ('Tổng giá trị của cả bốn nhóm bằng $%d$' % (sum(vals) + 4),
         'Sai. Tổng bốn nhóm là $4 \\cdot %d = %d$.' % (avg, sum(vals))),
    )
    p2 = (
        ('\\True Giá trị thích hợp điền vào dấu ``?\'\' của nhóm %s là $%d$' % (lbls[q_idx], ans),
         'Đúng. Giá trị của %s là $%d - (%s) = %d$.' % (lbls[q_idx], sum(vals), ' + '.join(str(vals[i]) for i in range(4) if i != q_idx), ans)),
        ('Giá trị thích hợp điền vào dấu ``?\'\' của nhóm %s là $%d$' % (lbls[q_idx], ans + 4),
         'Sai. Giá trị đúng là $%d$.' % ans),
    )
    if ans == mx:
        p3 = (
            ('\\True Sau khi hoàn thiện dấu ``?\'\', nhóm %s là nhóm có giá trị cao nhất ($%d$)' % (lbls[q_idx], ans),
             'Đúng. Trong bốn giá trị $%d, %d, %d, %d$, %s ($%d$) lớn nhất.' % (vals[0], vals[1], vals[2], vals[3], lbls[q_idx], ans)),
            ('Sau khi hoàn thiện dấu ``?\'\', nhóm %s có giá trị nhỏ nhất' % lbls[q_idx],
             'Sai. Nhóm %s có giá trị cao nhất ($%d$).' % (lbls[q_idx], ans)),
        )
    else:
        p3 = (
            ('\\True Giá trị lớn nhất trong cả bốn nhóm trên biểu đồ bằng $%d$' % mx,
             'Đúng. Bốn giá trị là $%d, %d, %d, %d$, giá trị lớn nhất là $%d$.' % (vals[0], vals[1], vals[2], vals[3], mx)),
            ('Sau khi hoàn thiện dấu ``?\'\', nhóm %s có giá trị lớn nhất' % lbls[q_idx],
             'Sai. Giá trị của %s là $%d$, nhỏ hơn giá trị lớn nhất $%d$.' % (lbls[q_idx], ans, mx)),
        )
    p4 = (
        ('\\True Chênh lệch giữa giá trị lớn nhất và nhỏ nhất trên biểu đồ là $%d$' % (mx - min(vals)),
         'Đúng. Hiệu lớn nhất và nhỏ nhất là $%d - %d = %d$.' % (mx, min(vals), mx - min(vals))),
        ('Chênh lệch giữa giá trị lớn nhất và nhỏ nhất trên biểu đồ là $%d$' % (mx - min(vals) + 4),
         'Sai. Hiệu đúng bằng $%d - %d = %d$.' % (mx, min(vals), mx - min(vals))),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
