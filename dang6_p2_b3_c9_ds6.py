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


def bt_dang6_p2_b3_c9_ds6(self):
    v0 = random.randint(10, 15)
    incs = random.sample([4, 6, 8, 10, 12], 4)
    vals = [v0, v0 + incs[0], v0 + incs[0] + incs[1], v0 + incs[0] + incs[1] + incs[2], v0 + sum(incs)]
    lbls = ['$K_1$', '$K_2$', '$K_3$', '$K_4$', '$K_5$']
    mx_tick = ((max(vals) + 9) // 10) * 10
    ticks = list(range(0, mx_tick + 1, 10))
    pic = _tikz_bar(lbls, vals, ticks, x_title='Mốc', y_title='Giá trị', show_vals=True, step_x=1.02)
    mx_inc = max(incs)
    i_mx = incs.index(mx_inc)
    tot = sum(vals)
    noidungcauhoi = 'Biểu đồ cột dưới đây thể hiện sự thay đổi của một đại lượng qua năm mốc liên tiếp $K_1, K_2, K_3, K_4, K_5$:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Từ $K_1$ đến $K_5$, giá trị đại lượng có xu hướng tăng liên tiếp',
         'Đúng. Vì $%d < %d < %d < %d < %d$.' % (vals[0], vals[1], vals[2], vals[3], vals[4])),
        ('Có một giai đoạn đại lượng bị giảm sút giữa $K_1$ và $K_5$',
         'Sai. Giá trị ở các mốc sau luôn lớn hơn mốc liền trước.'),
    )
    p2 = (
        ('\\True Mức tăng giữa hai mốc liên tiếp lớn nhất là $%d$ đơn vị (từ %s đến %s)' % (mx_inc, lbls[i_mx], lbls[i_mx + 1]),
         'Đúng. Các mức tăng liên tiếp lần lượt là $%d, %d, %d, %d$, lớn nhất là $%d$ từ %s sang %s.' % (incs[0], incs[1], incs[2], incs[3], mx_inc, lbls[i_mx], lbls[i_mx + 1])),
        ('Mức tăng giữa hai mốc liên tiếp là không đổi ở mọi giai đoạn',
         'Sai. Các mức tăng lần lượt là $%d, %d, %d, %d$ khác nhau.' % (incs[0], incs[1], incs[2], incs[3])),
    )
    p3 = (
        ('\\True Giá trị tại $K_5$ lớn hơn giá trị tại $K_1$ đúng $%d$ đơn vị' % (vals[4] - vals[0]),
         'Đúng. Chênh lệch là $%d - %d = %d$.' % (vals[4], vals[0], vals[4] - vals[0])),
        ('Giá trị tại $K_5$ lớn hơn giá trị tại $K_1$ đúng $%d$ đơn vị' % (vals[4] - vals[0] + 4),
         'Sai. Chênh lệch đúng bằng $%d - %d = %d$.' % (vals[4], vals[0], vals[4] - vals[0])),
    )
    p4 = (
        ('\\True Tổng năm giá trị trên biểu đồ bằng $%d$' % tot,
         'Đúng. Tổng cộng là $%d + %d + %d + %d + %d = %d$.' % (vals[0], vals[1], vals[2], vals[3], vals[4], tot)),
        ('Tổng hai giá trị đầu $K_1 + K_2$ lớn hơn giá trị tại $K_5$' if vals[0] + vals[1] < vals[4] else 'Tổng hai giá trị $K_1 + K_2$ bằng $%d$' % (vals[0] + vals[1] + 3),
         'Sai. $K_1 + K_2 = %d + %d = %d$, còn $K_5 = %d$.' % (vals[0], vals[1], vals[0] + vals[1], vals[4])),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
