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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')



def _tikz_picto(rows, icon='circle', note='', w_lbl=2.1):
    n_rows = len(rows)
    max_icons = max(fc + (1 if hf else 0) for _, fc, hf in rows)
    w_tot = w_lbl + max(3, max_icons) * 0.56 + 0.35
    h_row = 0.62
    h_tot = n_rows * h_row
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
    ]
    for r in range(1, n_rows):
        y_line = r * h_row
        lines.append('\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (y_line, w_tot, y_line))
    for i, (lbl, fc, hf) in enumerate(rows):
        yc = h_tot - (i + 0.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, lbl))
        for j in range(fc):
            xc = w_lbl + 0.42 + j * 0.54
            if icon == 'circle':
                lines.append('\\fill[black] (%.2f,%.2f) circle (0.14);' % (xc, yc))
            elif icon == 'square':
                lines.append('\\fill[black] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - 0.13, yc - 0.13, xc + 0.13, yc + 0.13))
            else:
                lines.append('\\fill[black] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;' % (xc, yc + 0.14, xc - 0.14, yc - 0.12, xc + 0.14, yc - 0.12))
        if hf:
            xc = w_lbl + 0.42 + fc * 0.54
            lines.append('\\fill[black] (%.2f,%.2f) ++(90:0.14) arc (90:270:0.14) -- cycle;' % (xc, yc))
            lines.append('\\draw[line width=1pt] (%.2f,%.2f) circle (0.14);' % (xc, yc))
    if note:
        lines.append('\\node[below] at (%.2f,-0.12) {%s};' % (w_tot / 2.0, note))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang5_p2_b2_c9_ds6(self):
    k = random.choice([2, 4, 6, 8])
    fulls = random.sample(range(1, 6), 4)
    h1, h2 = random.sample([0, 1, 2, 3], 2)
    halves = [i in (h1, h2) for i in range(4)]
    lbls = ['$A$', '$B$', '$C$', '$D$']
    rows = [(lbls[i], fulls[i], halves[i]) for i in range(4)]
    pic = _tikz_picto(rows, icon='circle', note='(Mỗi hình tròn nguyên ứng với $%d$ đơn vị)' % k, w_lbl=1.6)
    vals = [fulls[i] * k + (k // 2 if halves[i] else 0) for i in range(4)]
    tot = sum(vals)
    mx = max(vals)
    mn = min(vals)
    noidungcauhoi = 'Quan sát biểu đồ tranh dưới đây (nửa hình tròn ứng với một nửa giá trị của hình tròn nguyên):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Mỗi nửa hình tròn trên biểu đồ tranh ứng với $%d$ đơn vị' % (k // 2),
         'Đúng. Vì mỗi hình tròn nguyên ứng với $%d$ đơn vị nên nửa hình tròn ứng với $%d : 2 = %d$ đơn vị.' % (k, k, k // 2)),
        ('Mỗi nửa hình tròn trên biểu đồ tranh ứng với $%d$ đơn vị' % (k // 2 + 1),
         'Sai. Nửa hình tròn ứng với $%d : 2 = %d$ đơn vị.' % (k, k // 2)),
    )
    p2 = (
        ('\\True Giá trị của đối tượng %s bằng $%d$' % (lbls[h1], vals[h1]),
         'Đúng. Hàng %s có $%d$ hình tròn nguyên và $1$ nửa hình tròn nên có giá trị $%d \\cdot %d + %d = %d$.' % (lbls[h1], fulls[h1], fulls[h1], k, k // 2, vals[h1])),
        ('Giá trị của đối tượng %s bằng $%d$' % (lbls[h1], fulls[h1] * k),
         'Sai. Hàng %s còn có $1$ nửa hình tròn nữa nên giá trị là $%d \\cdot %d + %d = %d$.' % (lbls[h1], fulls[h1], k, k // 2, vals[h1])),
    )
    p3 = (
        ('\\True Tổng giá trị của cả bốn đối tượng $A, B, C, D$ bằng $%d$' % tot,
         'Đúng. Giá trị từng hàng là $%d, %d, %d, %d$, có tổng bằng $%d$.' % (vals[0], vals[1], vals[2], vals[3], tot)),
        ('Tổng giá trị của cả bốn đối tượng $A, B, C, D$ bằng $%d$' % (tot - k // 2),
         'Sai. Tổng đúng của bốn đối tượng bằng $%d$.' % tot),
    )
    p4 = (
        ('\\True Hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất bằng $%d$' % (mx - mn),
         'Đúng. Giá trị lớn nhất là $%d$, nhỏ nhất là $%d$, hiệu bằng $%d$.' % (mx, mn, mx - mn)),
        ('Hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất bằng $%d$' % (mx - mn + k),
         'Sai. Hiệu cần tính là $%d - %d = %d$.' % (mx, mn, mx - mn)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
