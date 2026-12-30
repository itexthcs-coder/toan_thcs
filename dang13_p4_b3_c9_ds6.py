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

def _tikz_negbar(labels, values, ticks, x_title='', y_title='', step_x=1.22, scale=1.0):
    n = len(labels)
    y_min = min(ticks)
    y_max = max(ticks)
    h_plot = 3.2
    sy = h_plot / float(y_max - y_min)
    y0 = -y_min * sy
    col_w = 0.52
    x_end = 0.8 + (n - 1) * step_x + 0.85
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=%.2f, font=\\footnotesize, line join=round, line cap=round, >=stealth]' % scale,
    ]
    for t in ticks:
        yt = y0 + t * sy
        if t != 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, t))
    lines.append('\\draw[->, line width=1pt] (0,%.2f)--(%.2f,%.2f) node[right] {%s};' % (y0, x_end, y0, x_title))
    lines.append('\\draw[->, line width=1pt] (0,-0.12)--(0,%.2f) node[above] {%s};' % (h_plot + 0.45, y_title))
    for i, (lbl, v) in enumerate(zip(labels, values)):
        xc = 0.8 + i * step_x
        yv = y0 + v * sy
        if v >= 0:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, y0, xc + col_w / 2.0, yv))
            lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, yv + 0.04, v))
        else:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, yv, xc + col_w / 2.0, y0))
            lines.append('\\node[below, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, yv - 0.04, v))
        lines.append('\\node[below] at (%.2f,-0.48) {%s};' % (xc, lbl))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang13_p4_b3_c9_ds6(self):
    while True:
        v1 = [random.choice([10, 12, 15, 20]) for _ in range(4)]
        deltas = random.sample([-6, -4, 3, 5, 8, 10], 4)
        v2 = [v1[i] + deltas[i] for i in range(4)]
        if any(d < 0 for d in deltas) and any(d > 0 for d in deltas) and all(0 < x <= 32 for x in v2):
            pcts = [Decimal(deltas[i] * 100) / Decimal(v1[i]) for i in range(4)]
            max_p = max(pcts)
            if pcts.count(max_p) == 1:
                break
    idx_max = pcts.index(max_p)
    lbls = ['$A$', '$B$', '$C$', '$D$']
    ticks_pos = [0, 8, 16, 24, 32]
    pic1 = _tikz_bar(lbls, v1, ticks_pos, x_title='Nhóm', y_title='Đợt 1', show_vals=True, scale=0.80, wrap_center=False)
    pic2 = _tikz_bar(lbls, v2, ticks_pos, x_title='Nhóm', y_title='Đợt 2', show_vals=True, scale=0.80, wrap_center=False)
    ticks_d = [-8, -4, 0, 4, 8, 12]
    pic_d = _tikz_negbar(lbls, deltas, ticks_d, x_title='Nhóm', y_title='Mức đổi', scale=0.82)
    pct_show = max_p.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    op_max = '=' if (deltas[idx_max] * 1000) % v1[idx_max] == 0 else '\\approx'
    noidungcauhoi = (
        'Hai biểu đồ cột sau biểu diễn số liệu của bốn nhóm $A, B, C, D$ ở Đợt $1$ và Đợt $2$:\n'
        '\\begin{center}\n%s\n\\quad\n%s\n\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê mức thay đổi (Đợt $2$ trừ Đợt $1$) của từng nhóm và vẽ biểu đồ cột biểu diễn các mức thay đổi đó.\n'
        '\\item Tìm nhóm có tỉ lệ phần trăm tăng cao nhất từ Đợt $1$ sang Đợt $2$ (tính tỉ lệ phần trăm tăng của nhóm đó, làm tròn đến hàng phần mười).\n'
        '\\end{enumEX}'
    ) % (pic1, pic2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng thống kê so sánh hai đợt và mức thay đổi:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Đợt $1$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Đợt $2$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Mức thay đổi & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Biểu đồ cột biểu diễn mức thay đổi (cột dưới trục ngang ứng với mức giảm):\\\\\n%s\n'
        '\\item Tỉ lệ phần trăm tăng ở các nhóm tăng trưởng ($\\text{Đợt 2} > \\text{Đợt 1}$) là: %s.\\\\\n'
        'Nhóm có tỉ lệ phần trăm tăng cao nhất là nhóm $%s$, tăng $\\dfrac{%d}{%d} \\cdot 100\\%% %s %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (
        v1[0], v1[1], v1[2], v1[3], v2[0], v2[1], v2[2], v2[3],
        deltas[0], deltas[1], deltas[2], deltas[3], pic_d,
        ', '.join('nhóm $%s$: $\\dfrac{%d}{%d} \\cdot 100\\%% %s %s\\%%$' % (lbls[i].strip('$'), deltas[i], v1[i], '=' if (deltas[i] * 1000) % v1[i] == 0 else '\\approx', _fmt_dec(pcts[i].quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))) for i in range(4) if deltas[i] > 0),
        lbls[idx_max].strip('$'), deltas[idx_max], v1[idx_max], op_max, _fmt_dec(pct_show)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
