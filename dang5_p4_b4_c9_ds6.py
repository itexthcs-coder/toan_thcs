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
    bx1, bx2 = min(x1, x2), max(x1, x2)
    by1, by2 = min(y1, y2), max(y1, y2)
    lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (bx1, by1, bx2, by2))
    lines.append('\\begin{scope}')
    lines.append('\\clip (%.2f,%.2f) rectangle (%.2f,%.2f);' % (bx1, by1, bx2, by2))
    w = bx2 - bx1
    h = by2 - by1
    d = 0.0
    while d < w + h + 0.14:
        lines.append('\\draw[line width=0.55pt] (%.2f,%.2f)--(%.2f,%.2f);' % (bx1 + d, by1, bx1 + d - h, by1 + h))
        d += 0.13
    lines.append('\\end{scope}')


def _tikz_double_negbar(labels, v1, v2, ticks, leg1='Dãy $I$', leg2='Dãy $II$', x_title='', y_title='', step_x=1.50, col_w=0.40):
    n = len(labels)
    y_min, y_max = min(ticks), max(ticks)
    h_plot = 3.2
    sy = h_plot / float(y_max - y_min)
    y0 = -y_min * sy
    x_end = 0.95 + (n - 1) * step_x + 1.05
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    for t in ticks:
        yt = y0 + t * sy
        if t != 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, t))
    lines.append('\\draw[->, line width=1pt] (0,%.2f)--(%.2f,%.2f) node[right] {%s};' % (y0, x_end, y0, x_title))
    lines.append('\\draw[->, line width=1pt] (0,-0.12)--(0,%.2f) node[above] {%s};' % (h_plot + 0.42, y_title))
    lx1 = max(1.05, x_end - 3.60)
    ly = h_plot + 0.48
    lines.append('\\filldraw[fill=white, draw=black, line width=0.9pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (lx1, ly, lx1 + 0.24, ly + 0.20))
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx1 + 0.28, ly + 0.10, leg1))
    lx2 = lx1 + 1.75
    _hatch_rect(lines, lx2, ly, lx2 + 0.24, ly + 0.20)
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx2 + 0.28, ly + 0.10, leg2))
    for i, (lbl, a, b) in enumerate(zip(labels, v1, v2)):
        xc = 0.95 + i * step_x
        ya = y0 + a * sy
        yb = y0 + b * sy
        if a >= 0:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - col_w, y0, xc, ya))
            lines.append('\\node[above, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%d$};' % (xc - col_w / 2.0, ya + 0.04, a))
        else:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - col_w, ya, xc, y0))
            lines.append('\\node[below, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%d$};' % (xc - col_w / 2.0, ya - 0.04, a))
        _hatch_rect(lines, xc, y0, xc + col_w, yb)
        if b >= 0:
            lines.append('\\node[above, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%d$};' % (xc + col_w / 2.0, yb + 0.04, b))
        else:
            lines.append('\\node[below, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%d$};' % (xc + col_w / 2.0, yb - 0.04, b))
        lines.append('\\node[below] at (%.2f,-0.48) {%s};' % (xc, lbl))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang5_p4_b4_c9_ds6(self):
    while True:
        v1 = [random.choice([-12, -10, -8, -4, 4, 6, 8, 10, 12]) for _ in range(4)]
        v2 = [random.choice([-11, -9, -6, -3, 3, 5, 7, 9, 11]) for _ in range(4)]
        if any(x < 0 for x in v1) and any(x < 0 for x in v2) and any(x > 0 for x in v1) and any(x > 0 for x in v2):
            s1, s2 = sum(v1), sum(v2)
            if s1 % 4 == 0 and s2 % 4 == 0:
                break
    lbls = ['$A$', '$B$', '$C$', '$D$']
    ticks = [-12, -8, -4, 0, 4, 8, 12]
    pic = _tikz_double_negbar(lbls, v1, v2, ticks, x_title='Nhóm', y_title='Giá trị')
    s1, s2 = sum(v1), sum(v2)
    m1, m2 = s1 // 4, s2 // 4
    r1, r2 = max(v1) - min(v1), max(v2) - min(v2)
    noidungcauhoi = (
        'Cho biểu đồ cột kép biểu diễn các số nguyên của hai dãy $I$ và $II$ như sau:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê đầy đủ các giá trị trên và giải thích quy ước hướng vẽ của cột âm và cột dương.\n'
        '\\item Tính tổng đại số, giá trị trung bình cộng và hiệu giữa giá trị lớn nhất với giá trị nhỏ nhất của từng dãy.\n'
        '\\end{enumEX}'
    ) % pic
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các cột hướng lên trên trục ngang (trục $0$) biểu diễn số nguyên dương; các cột hướng xuống dưới trục ngang biểu diễn số nguyên âm. Bảng thống kê:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Dãy $I$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Dãy $II$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Dãy $I$: tổng đại số $= %d$, trung bình cộng $= %d : 4 = %d$, hiệu cực đại -- cực tiểu $= %d - (%d) = %d$.\\\\\n'
        'Dãy $II$: tổng đại số $= %d$, trung bình cộng $= %d : 4 = %d$, hiệu cực đại -- cực tiểu $= %d - (%d) = %d$.\n'
        '\\end{enumEX}'
    ) % (
        v1[0], v1[1], v1[2], v1[3], v2[0], v2[1], v2[2], v2[3],
        s1, s1, m1, max(v1), min(v1), r1,
        s2, s2, m2, max(v2), min(v2), r2
    )
    return _p4_wrap(noidungcauhoi, loigiai)
