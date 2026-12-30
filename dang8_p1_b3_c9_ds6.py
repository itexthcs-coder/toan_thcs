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


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')



def _tikz_bar(labels, values, ticks, x_title='', y_title='', show_vals=True, q_idx=None, title=''):
    n = len(labels)
    max_y = max(ticks)
    h_plot = 3.0
    sy = h_plot / float(max_y)
    step_x = 1.05 if n <= 5 else 0.92
    col_w = 0.52 if n <= 5 else 0.46
    x_end = 0.75 + (n - 1) * step_x + 0.85
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    if title:
        lines.append('\\node[above] at (%.2f,%.2f) {\\textbf{%s}};' % (x_end / 2.0, h_plot + 0.55, title))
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
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang8_p1_b3_c9_ds6(self):
    inc = random.choice([True, False])
    v0 = random.randint(12, 18) if inc else random.randint(36, 44)
    diffs = [random.randint(4, 7) for _ in range(3)]
    if inc:
        vals = [v0, v0 + diffs[0], v0 + diffs[0] + diffs[1], v0 + sum(diffs)]
    else:
        vals = [v0, v0 - diffs[0], v0 - diffs[0] - diffs[1], v0 - sum(diffs)]
    lbls = ['$K_1$', '$K_2$', '$K_3$', '$K_4$']
    ticks = [0, 10, 20, 30, 40, 50]
    pic = _tikz_bar(lbls, vals, ticks, x_title='Mốc', y_title='Giá trị', show_vals=True)
    noidungcauhoi = 'Quan sát biểu đồ cột dưới đây qua các mốc $K_1, K_2, K_3, K_4$:\\\\\n%s\nNhận xét nào đúng về xu hướng thay đổi của dãy số liệu từ $K_1$ đến $K_4$?' % pic
    if inc:
        da = 'Số liệu có xu hướng tăng dần liên tiếp qua các mốc'
        ds = [
            'Số liệu có xu hướng giảm dần liên tiếp qua các mốc',
            'Số liệu giữ nguyên không đổi từ $K_1$ đến $K_4$',
            'Số liệu tăng ở đầu nhưng giảm ở mốc cuối cùng',
        ]
        loigiai = 'Vì $%d < %d < %d < %d$ (chiều cao các cột tăng dần từ trái sang phải), nên số liệu có xu hướng tăng dần.' % (vals[0], vals[1], vals[2], vals[3])
    else:
        da = 'Số liệu có xu hướng giảm dần liên tiếp qua các mốc'
        ds = [
            'Số liệu có xu hướng tăng dần liên tiếp qua các mốc',
            'Số liệu giữ nguyên không đổi từ $K_1$ đến $K_4$',
            'Số liệu giảm ở đầu nhưng tăng vọt ở mốc cuối cùng',
        ]
        loigiai = 'Vì $%d > %d > %d > %d$ (chiều cao các cột hạ thấp dần từ trái sang phải), nên số liệu có xu hướng giảm dần.' % (vals[0], vals[1], vals[2], vals[3])
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
