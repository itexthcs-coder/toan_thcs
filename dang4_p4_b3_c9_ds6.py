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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def _tikz_bar(labels, values, ticks, x_title='', y_title='', show_vals=True, q_idx=None, step_x=1.08, col_w=0.52, scale=1.0, wrap_center=True):
    n = len(labels)
    max_y = max(ticks)
    h_plot = 3.0
    sy = h_plot / float(max_y)
    x_end = 0.75 + (n - 1) * step_x + 0.85
    lines = []
    if wrap_center:
        lines.append('\\begin{center}')
    lines.append('\\begin{tikzpicture}[scale=%.2f, font=\\footnotesize, line join=round, line cap=round, >=stealth]' % scale)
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
    if wrap_center:
        lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang4_p4_b3_c9_ds6(self):
    avg = random.randint(12, 22)
    tot = 5 * avg
    while True:
        v1 = random.randint(8, 28)
        v2 = random.randint(8, 28)
        v3 = random.randint(8, 28)
        vx = tot - (v1 + v2 + v3)
        if 8 <= vx <= 36 and len({v1, v2, v3, vx}) == 4:
            break
    vals_raw = [v1, v2, v3, vx, 0]
    idx_zero = random.randint(0, 4)
    # Place 0 at idx_zero and vx at idx_q
    pool = [v1, v2, v3]
    random.shuffle(pool)
    vals = []
    idx_q = (idx_zero + random.randint(1, 4)) % 5
    p_i = 0
    for i in range(5):
        if i == idx_zero:
            vals.append(0)
        elif i == idx_q:
            vals.append(vx)
        else:
            vals.append(pool[p_i])
            p_i += 1
    lbls = ['$K_1$', '$K_2$', '$K_3$', '$K_4$', '$K_5$']
    max_v = max(vals)
    step = 10 if max_v > 25 else 5
    top_tick = ((max_v + step - 1) // step + 1) * step
    ticks = [i * step for i in range(top_tick // step + 1)]
    pic_q = _tikz_bar(lbls, vals, ticks, x_title='Nhóm', y_title='Giá trị', show_vals=True, q_idx=idx_q, step_x=1.02)
    pic_full = _tikz_bar(lbls, vals, ticks, x_title='Nhóm', y_title='Giá trị', show_vals=True, step_x=1.02)
    mx = max(vals)
    mx_lbl = lbls[vals.index(mx)].strip('$')
    pct_dec = (Decimal(mx * 100) / Decimal(tot)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    pct_op_mx = '=' if (mx * 1000) % tot == 0 else '\\approx'
    known_sum = sum(v for i, v in enumerate(vals) if i != idx_q)
    noidungcauhoi = (
        'Biểu đồ cột dưới đây biểu diễn giá trị của năm nhóm $K_1, K_2, K_3, K_4, K_5$, trong đó nhóm $%s$ có giá trị bằng $0$ và nhóm $%s$ bị che bởi dấu $?$:\\\\\n%s\n'
        'Biết trung bình cộng giá trị của cả năm nhóm bằng $%d$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm giá trị thích hợp thay cho dấu $?$ và giải thích ý nghĩa cột bằng $0$.\n'
        '\\item Vẽ lại biểu đồ cột hoàn chỉnh và tính tỉ lệ phần trăm của nhóm có giá trị lớn nhất so với tổng cả năm nhóm (làm tròn đến hàng phần mười).\n'
        '\\end{enumEX}'
    ) % (lbls[idx_zero].strip('$'), lbls[idx_q].strip('$'), pic_q, avg)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng giá trị của cả năm nhóm là: $5 \\cdot %d = %d$.\\\\\n'
        'Tổng bốn nhóm đã biết (kể cả nhóm có giá trị bằng $0$, tức nhóm đó không có số lượng/giá trị đóng góp) là: $%s = %d$.\\\\\n'
        'Giá trị cần thay cho dấu $?$ tại nhóm $%s$ là: $%d - %d = %d$.\n'
        '\\item Biểu đồ cột hoàn chỉnh sau khi điền đủ số liệu:\\\\\n%s\n'
        'Nhóm có giá trị lớn nhất là $%s$ với $%d$. Tỉ lệ phần trăm của $%s$ so với tổng là:\\\\\n'
        '$\\dfrac{%d}{%d} \\cdot 100\\%% %s %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (
        avg, tot,
        ' + '.join(str(v) for i, v in enumerate(vals) if i != idx_q), known_sum,
        lbls[idx_q].strip('$'), tot, known_sum, vx,
        pic_full, mx_lbl, mx, mx_lbl, mx, tot, pct_op_mx, _fmt_dec(pct_dec)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
