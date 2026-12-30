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
    leg_step = (2.35 / scale) if len(leg1) >= 6 else (1.85 / scale)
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

def bt_dang8_p4_b4_c9_ds6(self):
    a11 = Decimal(random.randint(12, 16)) + Decimal(random.choice([2, 4, 6])) / Decimal(10)
    a12 = Decimal(random.randint(18, 22)) + Decimal(random.choice([1, 3, 5])) / Decimal(10)
    a21 = Decimal(random.randint(3, 5)) + Decimal(random.choice([1, 3, 5])) / Decimal(10)
    a22 = Decimal(random.randint(8, 12)) + Decimal(random.choice([2, 4, 8])) / Decimal(10)
    ticks = [0, 5, 10, 15, 20, 25]
    pic1 = _tikz_double_bar(['Trạm $X$', 'Trạm $Y$'], [a11, a21], [a12, a22], ticks, leg1='Mốc $T_1$', leg2='Mốc $T_2$', x_title='Trạm', y_title='Giá trị', step_x=1.85, scale=0.80, wrap_center=False)
    pic2 = _tikz_double_bar(['Mốc $T_1$', 'Mốc $T_2$'], [a11, a12], [a21, a22], ticks, leg1='Trạm $X$', leg2='Trạm $Y$', x_title='Mốc', y_title='Giá trị', step_x=1.85, scale=0.80, wrap_center=False)
    px = (Decimal(a12 - a11) * Decimal(100) / a11).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    py = (Decimal(a22 - a21) * Decimal(100) / a21).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    noidungcauhoi = (
        'Bảng thống kê sau ghi lại kết quả đo (đơn vị quy ước) tại hai trạm $X, Y$ ở hai mốc $T_1, T_2$:\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|}\n'
        '\\hline\n'
        'Mốc / Trạm & Trạm $X$ & Trạm $Y$ \\\\\n'
        '\\hline\n'
        'Mốc $T_1$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        'Mốc $T_2$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vẽ hai biểu đồ cột kép theo hai cách ghép khác nhau (Hình 1 ghép theo Trạm, Hình 2 ghép theo Mốc) và cho biết cách nào giúp so sánh sự tăng giảm từ $T_1$ sang $T_2$ tại từng trạm thuận lợi hơn.\n'
        '\\item Tính tỉ lệ phần trăm tăng từ $T_1$ sang $T_2$ ở mỗi trạm (làm tròn đến hàng phần mười).\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(a11), _fmt_dec(a21), _fmt_dec(a12), _fmt_dec(a22))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hai biểu đồ cột kép tương ứng (Hình 1 bên trái, Hình 2 bên phải):\n'
        '\\begin{center}\n%s\n\\qquad\n%s\n\\end{center}\n'
        'Hình 1 giúp so sánh số liệu giữa $T_1$ và $T_2$ tại mỗi trạm trực quan và thuận lợi hơn vì hai cột của cùng một trạm đứng ngay cạnh nhau.\n'
        '\\item Tỉ lệ phần trăm tăng tại Trạm $X$: $\\dfrac{%s - %s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\\\\\n'
        'Tỉ lệ phần trăm tăng tại Trạm $Y$: $\\dfrac{%s - %s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (pic1, pic2, _fmt_dec(a12), _fmt_dec(a11), _fmt_dec(a11), _fmt_dec(px), _fmt_dec(a22), _fmt_dec(a21), _fmt_dec(a21), _fmt_dec(py))
    return _p4_wrap(noidungcauhoi, loigiai)
