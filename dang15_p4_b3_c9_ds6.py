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

def bt_dang15_p4_b3_c9_ds6(self):
    mean_v = random.randint(12, 20)
    while True:
        d1 = random.randint(-7, -2)
        d2 = random.randint(-7, -2)
        d3 = random.randint(2, 8)
        d4 = -(d1 + d2 + d3)
        if d4 >= 2 and len({d1, d2, d3, d4}) == 4:
            break
    vals = [mean_v + d1, mean_v + d2, mean_v + d3, mean_v + d4]
    random.shuffle(vals)
    moves = sum(max(0, v - mean_v) for v in vals)
    lbls = ['$C_1$', '$C_2$', '$C_3$', '$C_4$']
    top_tick = ((max(vals) + 4) // 5 + 1) * 5
    ticks = [i * 5 for i in range(top_tick // 5 + 1)]
    pic_old = _tikz_bar(lbls, vals, ticks, x_title='Cột', y_title='Giá trị', show_vals=True)
    pic_new = _tikz_bar(lbls, [mean_v] * 4, ticks, x_title='Cột', y_title='Giá trị', show_vals=True)
    tot = 4 * mean_v
    noidungcauhoi = (
        'Cho biểu đồ cột biểu diễn giá trị của bốn cột $C_1, C_2, C_3, C_4$ như sau:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh rằng có thể chuyển các đơn vị từ các cột cao sang các cột thấp để cả bốn cột có chiều cao bằng nhau (là số tự nhiên), tìm chiều cao chung đó.\n'
        '\\item Tính số đơn vị ít nhất cần chuyển đi và vẽ biểu đồ cột sau khi đã san bằng chiều cao.\n'
        '\\end{enumEX}'
    ) % pic_old
    highs = [(lbls[i].strip('$'), vals[i], vals[i] - mean_v) for i in range(4) if vals[i] > mean_v]
    lows = [(lbls[i].strip('$'), vals[i], mean_v - vals[i]) for i in range(4) if vals[i] < mean_v]
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng giá trị của cả bốn cột là: $%d + %d + %d + %d = %d$.\\\\\n'
        'Vì $%d$ chia hết cho $4$ ($%d : 4 = %d$), nên ta hoàn toàn có thể điều chuyển nội bộ giữa các cột để mỗi cột đều đạt chiều cao chung là $%d$.\n'
        '\\item Các cột cao hơn $%d$ cần chuyển đi phần dư gồm: %s.\\\\\n'
        'Các cột thấp hơn $%d$ cần nhận thêm đúng bằng: %s.\\\\\n'
        'Vậy tổng số đơn vị ít nhất cần chuyển là $%d$ đơn vị. Biểu đồ cột sau khi san bằng:\\\\\n%s\n'
        '\\end{enumEX}'
    ) % (
        vals[0], vals[1], vals[2], vals[3], tot, tot, tot, mean_v, mean_v, mean_v,
        ' và '.join('$%s$ chuyển $%d - %d = %d$' % (n, v, mean_v, df) for n, v, df in highs),
        mean_v,
        ' và '.join('$%s$ nhận $%d - %d = %d$' % (n, mean_v, v, df) for n, v, df in lows),
        moves, pic_new
    )
    return _p4_wrap(noidungcauhoi, loigiai)
