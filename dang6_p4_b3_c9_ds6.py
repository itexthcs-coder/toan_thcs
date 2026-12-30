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

def _tikz_tally_table(rows, w_lbl=2.2):
    n_rows = len(rows)
    max_boxes = max((c + 4) // 5 for _, c in rows)
    w_tot = w_lbl + max(2, max_boxes) * 0.50 + 0.30
    h_row = 0.62
    h_tot = n_rows * h_row
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
    ]
    for r in range(1, n_rows):
        lines.append('\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (r * h_row, w_tot, r * h_row))
    for i, (lbl, cnt) in enumerate(rows):
        yc = h_tot - (i + 0.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, lbl))
        full_b = cnt // 5
        rem = cnt % 5
        n_boxes = full_b + (1 if rem > 0 else 0)
        for b in range(n_boxes):
            x0 = w_lbl + 0.22 + b * 0.48
            y0 = yc - 0.16
            s = 0.32
            k_strokes = 5 if b < full_b else rem
            if k_strokes >= 1:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0, x0, y0 + s))
            if k_strokes >= 2:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0 + s, x0 + s, y0 + s))
            if k_strokes >= 3:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0 + s, y0 + s, x0 + s, y0))
            if k_strokes >= 4:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0 + s, y0, x0, y0))
            if k_strokes >= 5:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0 + s, x0 + s, y0))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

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

def bt_dang6_p4_b3_c9_ds6(self):
    d = random.choice([3, 4, 5])
    while True:
        ks = random.sample(range(1, 5), 4)
        vals = [k * d for k in ks]
        if max(vals) <= 20 and len(set(vals)) == 4:
            break
    lbls = ['$A$', '$B$', '$C$', '$D$']
    rows = [(lbls[i], vals[i]) for i in range(4)]
    pic_t = _tikz_tally_table(rows, w_lbl=1.4)
    step = d
    top_tick = ((max(vals) + step - 1) // step + 1) * step
    ticks = [i * step for i in range(top_tick // step + 1)]
    pic_b = _tikz_bar(lbls, vals, ticks, x_title='Nhóm', y_title='Số lượng', show_vals=True)
    tot = sum(vals)
    noidungcauhoi = (
        'Bảng kiểm đếm dưới đây ghi lại số phần tử của bốn nhóm $A, B, C, D$ (mỗi cạnh hoặc đường chéo của ô vuông ứng với $1$ phần tử):\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê và vẽ biểu đồ cột (chọn vạch chia trục đứng là bội của $%d$) biểu diễn dữ liệu trên.\n'
        '\\item Chứng minh rằng tổng số phần tử của hai nhóm bất kì trong bốn nhóm trên luôn chia hết cho $%d$.\n'
        '\\end{enumEX}'
    ) % (pic_t, d, d)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mỗi ô vuông đủ có $5$ nét gạch ứng với $5$ phần tử. Đếm số nét gạch ta có bảng thống kê:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số phần tử & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Biểu đồ cột với bước chia trục đứng bằng $%d$:\\\\\n%s\n'
        '\\item Ta thấy $%d = %d \\cdot %d$, $%d = %d \\cdot %d$, $%d = %d \\cdot %d$, $%d = %d \\cdot %d$ nên cả bốn số liệu đều chia hết cho $%d$.\\\\\n'
        'Theo tính chất chia hết của một tổng, tổng của hai số bất kì trong bốn số $%d, %d, %d, %d$ luôn chia hết cho $%d$. (Tổng cả bốn nhóm bằng $%d$ cũng chia hết cho $%d$).\n'
        '\\end{enumEX}'
    ) % (
        vals[0], vals[1], vals[2], vals[3], d, pic_b,
        vals[0], ks[0], d, vals[1], ks[1], d, vals[2], ks[2], d, vals[3], ks[3], d, d,
        vals[0], vals[1], vals[2], vals[3], d, tot, d
    )
    return _p4_wrap(noidungcauhoi, loigiai)
