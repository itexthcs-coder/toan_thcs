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

def _tikz_broken_bar(labels, values, base, step, n_steps, x_title='', y_title='', step_x=1.08, col_w=0.52):
    n = len(labels)
    h_plot = 3.0
    dy = h_plot / float(n_steps + 1)
    x_end = 0.75 + (n - 1) * step_x + 0.85
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=0.8pt] (-0.06,0)--(0.06,0);',
        '\\node[left] at (-0.08,0) {$0$};',
    ]
    for k in range(n_steps + 1):
        val_t = base + k * step
        yt = (k + 1) * dy
        lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, val_t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (x_end, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (h_plot + 0.42, y_title))
    for i, (lbl, v) in enumerate(zip(labels, values)):
        xc = 0.75 + i * step_x
        hv = dy + (v - base) / float(step) * dy
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, xc + col_w / 2.0, hv))
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
        lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, hv + 0.04, v))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang8_p4_b3_c9_ds6(self):
    base = random.choice([40, 50, 60])
    step = 10
    v1 = base + 10
    v2 = base + 20
    v3 = base + 30
    lbls = ['$A$', '$B$', '$C$']
    vals = [v1, v2, v3]
    ticks1 = [0, 20, 40, 60, 80, 100]
    pic1 = _tikz_bar(lbls, vals, ticks1, x_title='Nhóm', y_title='Giá trị', show_vals=True, step_x=1.08)
    # Build misleading chart starting at base directly on y=0 axis
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    h_plot = 3.0
    sy = h_plot / 40.0
    for k in range(5):
        vt = base + k * 10
        yt = (vt - base) * sy
        if k > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(3.8,%.2f);' % (yt, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, vt))
    lines.append('\\draw[->, line width=1pt] (0,0)--(4.1,0) node[right] {Nhóm};')
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,3.42) node[above] {Giá trị};')
    for i, (lbl, v) in enumerate(zip(lbls, vals)):
        xc = 0.8 + i * 1.05
        hv = (v - base) * sy
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - 0.25, xc + 0.25, hv))
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
        lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, hv + 0.04, v))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    pic2 = '\n'.join(lines)
    fr = Fraction(v3, v1)
    fr_tex = str(fr.numerator) if fr.denominator == 1 else '\\dfrac{%d}{%d}' % (fr.numerator, fr.denominator)
    pct_more = (Decimal(v3 - v1) * Decimal(100) / Decimal(v1)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    pct_op = '=' if ((v3 - v1) * 1000) % v1 == 0 else '\\approx'
    noidungcauhoi = (
        'Cùng một bảng số liệu về ba nhóm $A, B, C$, hai học sinh vẽ hai biểu đồ cột như sau:\\\\\n'
        '\\textit{Biểu đồ 1 (trục đứng bắt đầu từ $0$):}\\\\\n%s\n'
        '\\textit{Biểu đồ 2 (trục đứng đặt gốc tại $%d$):}\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì sao nhìn trực quan vào Biểu đồ 2 người đọc dễ hiểu nhầm rằng giá trị của nhóm $C$ gấp $3$ lần giá trị của nhóm $A$?\n'
        '\\item Tính tỉ số thực tế giữa giá trị của nhóm $C$ và nhóm $A$ (dạng phân số tối giản) và cho biết nhóm $C$ nhiều hơn nhóm $A$ bao nhiêu phần trăm (làm tròn đến hàng phần mười).\n'
        '\\end{enumEX}'
    ) % (pic1, base, pic2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ở Biểu đồ 2, trục đứng không bắt đầu từ $0$ mà đặt mốc dưới cùng tại $%d$ (không ghi rõ đoạn thu gọn), nên chiều cao hình chữ nhật vẽ được chỉ tỉ lệ với phần vượt trên $%d$ là $%d - %d = 10$ (nhóm $A$) và $%d - %d = 30$ (nhóm $C$). Do đó cột $C$ cao gấp $3$ lần cột $A$ về mặt hình vẽ, gây hiểu nhầm tỉ lệ thực tế.\n'
        '\\item Giá trị thực tế của nhóm $A$ và $C$ lần lượt là $%d$ và $%d$.\\\\\n'
        'Tỉ số thực tế của nhóm $C$ so với nhóm $A$ là: $\\dfrac{%d}{%d} = %s$.\\\\\n'
        'Nhóm $C$ nhiều hơn nhóm $A$ số phần trăm là: $\\dfrac{%d - %d}{%d} \\cdot 100\\%% = \\dfrac{20}{%d} \\cdot 100\\%% %s %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (base, base, v1, base, v3, base, v1, v3, v3, v1, fr_tex, v3, v1, v1, v1, pct_op, _fmt_dec(pct_more))
    return _p4_wrap(noidungcauhoi, loigiai)
