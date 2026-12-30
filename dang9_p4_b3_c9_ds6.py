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

def bt_dang9_p4_b3_c9_ds6(self):
    u1 = random.randint(6, 14)
    d = random.randint(3, 7)
    vals = [u1 + i * d for i in range(5)]
    # In table/chart: u1, ?, u3, ?, u5 (indices 1 and 3 are x and y)
    x_val, y_val = vals[1], vals[3]
    tot = sum(vals)
    lbls = ['$S_1$', '$S_2$', '$S_3$', '$S_4$', '$S_5$']
    max_t = ((vals[4] + 9) // 10) * 10
    step = 5 if max_t <= 35 else 10
    ticks = [i * step for i in range(max_t // step + 1)]
    # Show chart with ? on S2 and S4 using custom labels
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    h_plot = 3.0
    sy = h_plot / float(max(ticks))
    x_end = 0.75 + 4 * 1.02 + 0.85
    for t in ticks:
        yt = t * sy
        if t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {Số hạng};' % x_end)
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {Giá trị};' % (h_plot + 0.42))
    for i, (lbl, v) in enumerate(zip(lbls, vals)):
        xc = 0.75 + i * 1.02
        hv = v * sy
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - 0.25, xc + 0.25, hv))
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
        top_txt = '$x$' if i == 1 else ('$y$' if i == 3 else '$%d$' % v)
        lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {%s};' % (xc, hv + 0.04, top_txt))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    pic = '\n'.join(lines)
    noidungcauhoi = (
        'Biểu đồ cột dưới đây biểu diễn một dãy năm số hạng $S_1, S_2, S_3, S_4, S_5$ tăng đều nhau từ trái sang phải, trong đó hai giá trị tại $S_2$ và $S_4$ được kí hiệu là $x$ và $y$:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm quy luật tăng của dãy số từ các cột đã biết, từ đó xác định $x$ và $y$.\n'
        '\\item Lập bảng thống kê đầy đủ cả năm số hạng và tính tổng năm số hạng theo hai cách (cộng trực tiếp và ghép cặp đối xứng).\n'
        '\\end{enumEX}'
    ) % pic
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Do năm số hạng tăng đều nhau (hiệu hai số liên tiếp không đổi bằng $d$), ta có $S_3 - S_1 = 2d$ và $S_5 - S_3 = 2d$.\\\\\n'
        'Suy ra $2d = %d - %d = %d \\Rightarrow d = %d$.\\\\\n'
        'Vậy $x = S_1 + d = %d + %d = %d$ và $y = S_3 + d = %d + %d = %d$.\n'
        '\\item Bảng thống kê đầy đủ:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\n'
        'Số hạng & $S_1$ & $S_2$ & $S_3$ & $S_4$ & $S_5$ \\\\\n'
        '\\hline\n'
        'Giá trị & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\textit{Cách 1 (cộng trực tiếp):} $%d + %d + %d + %d + %d = %d$.\\\\\n'
        '\\textit{Cách 2 (ghép cặp):} $(%d + %d) + (%d + %d) + %d = %d + %d + %d = %d$ (hoặc $5 \\cdot %d = %d$).\n'
        '\\end{enumEX}'
    ) % (
        vals[2], vals[0], 2 * d, d,
        vals[0], d, x_val, vals[2], d, y_val,
        vals[0], vals[1], vals[2], vals[3], vals[4],
        vals[0], vals[1], vals[2], vals[3], vals[4], tot,
        vals[0], vals[4], vals[1], vals[3], vals[2], vals[0] + vals[4], vals[1] + vals[3], vals[2], tot, vals[2], tot
    )
    return _p4_wrap(noidungcauhoi, loigiai)
