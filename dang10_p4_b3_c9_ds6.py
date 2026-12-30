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

def bt_dang10_p4_b3_c9_ds6(self):
    start_n = random.randint(10, 40)
    n_count = random.choice([18, 19, 21, 22])
    nums = list(range(start_n, start_n + n_count))
    groups = {0: [], 1: [], 2: [], 3: []}
    for v in nums:
        groups[v % 4].append(v)
    cnts = [len(groups[r]) for r in range(4)]
    lbls = ['Dư $0$', 'Dư $1$', 'Dư $2$', 'Dư $3$']
    ticks = [0, 2, 4, 6, 8]
    pic = _tikz_bar(lbls, cnts, ticks, x_title='Số dư', y_title='Số lượng', show_vals=True, step_x=1.2)
    mx = max(cnts)
    mn = min(cnts)
    mx_rems = ', '.join('dư $%d$' % r for r in range(4) if cnts[r] == mx)
    mn_rems = ', '.join('dư $%d$' % r for r in range(4) if cnts[r] == mn)
    noidungcauhoi = (
        'Xét tập hợp gồm $%d$ số tự nhiên liên tiếp từ $%d$ đến $%d$. Ta phân loại các số này vào bốn nhóm theo số dư khi chia cho $4$ (chia hết tức dư $0$, dư $1$, dư $2$, dư $3$).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê số lượng các số thuộc mỗi nhóm.\n'
        '\\item Vẽ biểu đồ cột biểu diễn bảng thống kê ở câu a và nhận xét nhóm nào có nhiều phần tử nhất, nhóm nào có ít phần tử nhất.\n'
        '\\end{enumEX}'
    ) % (n_count, start_n, start_n + n_count - 1)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê từng nhóm theo số dư khi chia cho $4$:\\\\\n'
        '- Dư $0$: $%s$ (gồm $%d$ số);\\\\\n'
        '- Dư $1$: $%s$ (gồm $%d$ số);\\\\\n'
        '- Dư $2$: $%s$ (gồm $%d$ số);\\\\\n'
        '- Dư $3$: $%s$ (gồm $%d$ số).\\\\\n'
        'Bảng thống kê:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Số dư khi chia cho $4$ & Dư $0$ & Dư $1$ & Dư $2$ & Dư $3$ \\\\\n'
        '\\hline\n'
        'Số lượng số & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Biểu đồ cột biểu diễn bảng thống kê:\\\\\n%s\n'
        'Nhận xét: Các nhóm có nhiều phần tử nhất là %s (với $%d$ số); các nhóm có ít phần tử nhất là %s (với $%d$ số).\n'
        '\\end{enumEX}'
    ) % (
        ', '.join(str(x) for x in groups[0]), cnts[0],
        ', '.join(str(x) for x in groups[1]), cnts[1],
        ', '.join(str(x) for x in groups[2]), cnts[2],
        ', '.join(str(x) for x in groups[3]), cnts[3],
        cnts[0], cnts[1], cnts[2], cnts[3],
        pic, mx_rems, mx, mn_rems, mn
    )
    return _p4_wrap(noidungcauhoi, loigiai)
