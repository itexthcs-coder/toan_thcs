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

def bt_dang11_p4_b3_c9_ds6(self):
    step_gcd = random.choice([4, 5, 6])
    while True:
        x_val = random.randint(4, 10)
        # Ensure coefficients yield exact multiples of step_gcd and distinct values
        a = random.randint(1, 5)
        b = random.randint(1, 5)
        c = random.randint(1, 5)
        d = random.randint(1, 5)
        # heights: 2x+a, 3x-b, x+c, 4x-d -> wait we want them multiples of step_gcd!
        # Let's construct offsets relative to x_val so they are multiples of step_gcd
        m_vals = random.sample(range(2, 7), 4)
        vals = [m * step_gcd for m in m_vals]
        # v1 = x + c1, v2 = 2x + c2, v3 = 3x + c3, v4 = 2x + c4
        c1 = vals[0] - x_val
        c2 = vals[1] - 2 * x_val
        c3 = vals[2] - 3 * x_val
        c4 = vals[3] - 2 * x_val
        if math.gcd(math.gcd(vals[0], vals[1]), math.gcd(vals[2], vals[3])) == step_gcd and all(abs(ci) <= 15 and ci != 0 for ci in [c1, c2, c3, c4]):
            break
    tot = sum(vals)
    sum_c = c1 + c2 + c3 + c4
    rhs = tot
    def fmt_lin(coef, const):
        base_s = 'x' if coef == 1 else ('%dx' % coef)
        return '%s + %d' % (base_s, const) if const > 0 else '%s - %d' % (base_s, -const)
    e1, e2, e3, e4 = fmt_lin(1, c1), fmt_lin(2, c2), fmt_lin(3, c3), fmt_lin(2, c4)
    lbls = ['$A$', '$B$', '$C$', '$D$']
    top_tick = ((max(vals) + step_gcd - 1) // step_gcd + 1) * step_gcd
    ticks = [i * step_gcd for i in range(top_tick // step_gcd + 1)]
    pic = _tikz_bar(lbls, vals, ticks, x_title='Cột', y_title='Chiều cao', show_vals=True)
    sum_c_str = '+ %d' % sum_c if sum_c >= 0 else '- %d' % (-sum_c)
    noidungcauhoi = (
        'Chiều cao (tính theo đơn vị quy ước) của bốn cột $A, B, C, D$ trong một biểu đồ cột lần lượt là $%s$, $%s$, $%s$ và $%s$ (với $x$ là số tự nhiên).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Biết tổng chiều cao của cả bốn cột bằng $%d$. Hãy tìm $x$ và lập bảng giá trị chiều cao của bốn cột $A, B, C, D$.\n'
        '\\item Chọn khoảng chia trên trục đứng bằng ước chung lớn nhất của bốn chiều cao vừa tìm được và vẽ biểu đồ cột tương ứng.\n'
        '\\end{enumEX}'
    ) % (e1, e2, e3, e4, tot)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Theo đề bài, ta có phương trình tổng chiều cao bốn cột:\\\\\n'
        '$(%s) + (%s) + (%s) + (%s) = %d$\\\\\n'
        '$8x %s = %d$\\\\\n'
        '$8x = %d$\\\\\n'
        '$x = %d$.\\\\\n'
        'Thay $x = %d$, ta được chiều cao bốn cột trong bảng thống kê sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Cột & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Chiều cao & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Ta có $\\text{ƯCLN}(%d, %d, %d, %d) = %d$, nên ta chọn bước chia trục đứng là $%d$ đơn vị. Biểu đồ cột:\\\\\n%s\n'
        '\\end{enumEX}'
    ) % (
        e1, e2, e3, e4, tot, sum_c_str, tot, tot - sum_c, x_val, x_val,
        vals[0], vals[1], vals[2], vals[3],
        vals[0], vals[1], vals[2], vals[3], step_gcd, step_gcd, pic
    )
    return _p4_wrap(noidungcauhoi, loigiai)
