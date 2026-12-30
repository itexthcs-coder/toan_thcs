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

def _tikz_hbar(labels, values, ticks, x_title='', y_title=''):
    n = len(labels)
    max_x = max(ticks)
    w_plot = 3.8
    sx = w_plot / float(max_x)
    step_y = 0.65
    bar_h = 0.34
    y_end = 0.55 + (n - 1) * step_y + 0.65
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    for t in ticks:
        xt = t * sx
        if t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (%.2f,0)--(%.2f,%.2f);' % (xt, xt, y_end - 0.2))
        lines.append('\\draw[line width=0.8pt] (%.2f,-0.06)--(%.2f,0.06);' % (xt, xt))
        lines.append('\\node[below] at (%.2f,-0.08) {$%d$};' % (xt, t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (w_plot + 0.5, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (y_end, y_title))
    for i, (lbl, v) in enumerate(zip(labels, values)):
        yc = 0.55 + i * step_y
        wv = v * sx
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (0,%.2f) rectangle (%.2f,%.2f);' % (yc - bar_h / 2.0, wv, yc + bar_h / 2.0))
        lines.append('\\node[left] at (-0.08,%.2f) {%s};' % (yc, lbl))
        lines.append('\\node[right, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (wv + 0.05, yc, v))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang3_p4_b3_c9_ds6(self):
    step = random.choice([4, 5])
    while True:
        mults = random.sample(range(2, 9), 4)
        vals = [m * step for m in mults]
        s_odd = vals[0] + vals[2]
        s_even = vals[1] + vals[3]
        if s_odd != s_even:
            break
    lbls_v = ['$G_1$', '$G_2$', '$G_3$', '$G_4$']
    max_t = ((max(vals) + step - 1) // step + 1) * step
    ticks = [i * step for i in range(max_t // step + 1)]
    pic_v = _tikz_bar(lbls_v, vals, ticks, x_title='Nhóm', y_title='Điểm', show_vals=True)
    pic_h = _tikz_hbar(lbls_v, vals, ticks, x_title='Điểm', y_title='Nhóm')
    fr = Fraction(s_odd, s_even)
    if fr.denominator == 1:
        fr_tex = str(fr.numerator)
    else:
        fr_tex = '\\dfrac{%d}{%d}' % (fr.numerator, fr.denominator)
    noidungcauhoi = (
        'Cho biểu đồ cột đứng biểu diễn điểm số của bốn nhóm $G_1, G_2, G_3, G_4$:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê và vẽ biểu đồ thanh ngang tương ứng với biểu đồ cột trên.\n'
        '\\item Tính tỉ số giữa tổng điểm hai nhóm $G_1, G_3$ và tổng điểm hai nhóm $G_2, G_4$ (viết dưới dạng phân số tối giản hoặc số nguyên).\n'
        '\\end{enumEX}'
    ) % pic_v
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng thống kê điểm số bốn nhóm:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $G_1$ & $G_2$ & $G_3$ & $G_4$ \\\\\n'
        '\\hline\n'
        'Điểm số & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Biểu đồ thanh ngang tương ứng:\\\\\n%s\n'
        '\\item Tổng điểm hai nhóm $G_1, G_3$ là: $%d + %d = %d$.\\\\\n'
        'Tổng điểm hai nhóm $G_2, G_4$ là: $%d + %d = %d$.\\\\\n'
        'Tỉ số cần tìm là: $\\dfrac{%d}{%d} = %s$.\n'
        '\\end{enumEX}'
    ) % (vals[0], vals[1], vals[2], vals[3], pic_h, vals[0], vals[2], s_odd, vals[1], vals[3], s_even, s_odd, s_even, fr_tex)
    return _p4_wrap(noidungcauhoi, loigiai)
