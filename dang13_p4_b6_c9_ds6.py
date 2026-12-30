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


def _tikz_double_bar(labels, v1, v2, ticks, leg1='Dãy $I$', leg2='Dãy $II$'):
    n = len(labels)
    h_plot = 3.0
    max_y = max(ticks)
    sy = h_plot / float(max_y)
    step_x = 1.45
    col_w = 0.42
    x_end = 0.95 + (n - 1) * step_x + 1.05
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    for t in ticks:
        yt = float(t) * sy
        if t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {Kết quả};' % x_end)
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {Số lần};' % (h_plot + 0.35))
    lx1 = max(1.05, x_end - 3.6)
    ly = h_plot + 0.42
    lines.append('\\filldraw[fill=white, draw=black, line width=0.9pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (lx1, ly, lx1 + 0.24, ly + 0.20))
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx1 + 0.28, ly + 0.10, leg1))
    lx2 = lx1 + 1.8
    _hatch_rect(lines, lx2, ly, lx2 + 0.24, ly + 0.20)
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx2 + 0.28, ly + 0.10, leg2))
    for i, (lbl, a, b) in enumerate(zip(labels, v1, v2)):
        xc = 0.95 + i * step_x
        ha = float(a) * sy
        hb = float(b) * sy
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - col_w, xc, ha))
        _hatch_rect(lines, xc, 0.0, xc + col_w, hb)
        lines.append('\\node[above, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%d$};' % (xc - col_w / 2.0, ha + 0.04, a))
        lines.append('\\node[above, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%d$};' % (xc + col_w / 2.0, hb + 0.04, b))
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang13_p4_b6_c9_ds6(self):
    labels = ['$A$', '$B$', '$C$', '$D$']
    step = 5
    while True:
        v1 = [k * step for k in random.sample(range(1, 8), 4)]
        v2 = [k * step for k in random.sample(range(1, 8), 4)]
        n1, n2 = sum(v1), sum(v2)
        if n1 in (50, 80, 100) and n2 in (50, 80, 100) and Fraction(v1[0], n1) != Fraction(v2[0], n2):
            break
    ticks = [k * step for k in range(8)]
    pic = _tikz_double_bar(labels, v1, v2, ticks)
    fa1, fa2 = Fraction(v1[0], n1), Fraction(v2[0], n2)
    fbc_pool = Fraction(v1[1] + v1[2] + v2[1] + v2[2], n1 + n2)
    fmt = lambda f: ('\\dfrac{%d}{%d}' % (f.numerator, f.denominator), _fmt_dec(Decimal(f.numerator * 100) / Decimal(f.denominator)))
    sa1, pa1 = fmt(fa1)
    sa2, pa2 = fmt(fa2)
    sbc, _ = fmt(fbc_pool)
    pct_bc_dec = Decimal(fbc_pool.numerator * 100) / Decimal(fbc_pool.denominator)
    s_bc_raw = format(pct_bc_dec.normalize(), 'f')
    bc_pct_str = (' = %s\\%%' % _fmt_dec(pct_bc_dec)) if ('.' not in s_bc_raw or len(s_bc_raw.split('.')[1]) <= 2) else ''
    hi_a = 'Dãy $I$' if fa1 > fa2 else 'Dãy $II$'
    noidungcauhoi = (
        'Biểu đồ cột kép dưới đây ghi lại số lần xuất hiện bốn kết quả $A, B, C, D$ trong hai dãy thử nghiệm $I$ và $II$:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tổng số lần thực hiện của Dãy $I$, Dãy $II$ và xác suất thực nghiệm của kết quả $A$ ở từng dãy.\n'
        '\\item Kết quả $A$ ở dãy nào có xác suất thực nghiệm cao hơn?\n'
        '\\item Nếu gộp cả hai dãy thành $%d$ lần thử, hãy tính xác suất thực nghiệm chung (viết dưới dạng phân số tối giản) của sự kiện “Thu được kết quả $B$ hoặc $C$”.\n'
        '\\end{enumEX}'
    ) % (pic, n1 + n2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Dãy $I$ có $%d + %d + %d + %d = %d$ lần; xác suất của $A$ là $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Dãy $II$ có $%d + %d + %d + %d = %d$ lần; xác suất của $A$ là $\\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\item So sánh $%s\\%%$ và $%s\\%%$ thấy %s có xác suất thực nghiệm của $A$ cao hơn.\n'
        '\\item Tổng số lần ra $B$ hoặc $C$ ở cả hai dãy là $(%d + %d) + (%d + %d) = %d$ trên tổng $%d$ lần.\\\\\n'
        'Xác suất thực nghiệm chung là $\\dfrac{%d}{%d} = %s%s$.\n'
        '\\end{enumEX}'
    ) % (
        v1[0], v1[1], v1[2], v1[3], n1, v1[0], n1, sa1, pa1,
        v2[0], v2[1], v2[2], v2[3], n2, v2[0], n2, sa2, pa2,
        pa1, pa2, hi_a,
        v1[1], v1[2], v2[1], v2[2], v1[1] + v1[2] + v2[1] + v2[2], n1 + n2,
        v1[1] + v1[2] + v2[1] + v2[2], n1 + n2, sbc, bc_pct_str
    )
    return _p4_wrap(noidungcauhoi, loigiai)
