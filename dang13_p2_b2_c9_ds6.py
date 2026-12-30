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


def bt_dang13_p2_b2_c9_ds6(self):
    k = random.choice([3, 4, 5, 6])
    counts = random.sample(range(2, 7), 4)
    lbls = ['$N_1$', '$N_2$', '$N_3$', '$N_4$']
    rows = [(lbls[i], counts[i], False) for i in range(4)]
    pic = _tikz_picto(rows, icon='square', note='(Giá trị mỗi $\\blacksquare$ là một số tự nhiên $k$ chưa biết)', w_lbl=1.6)
    val0 = counts[0] * k
    vals = [c * k for c in counts]
    tot = sum(vals)
    noidungcauhoi = 'Cho biểu đồ tranh dưới đây biểu diễn số liệu của bốn nhóm $N_1, N_2, N_3, N_4$, trong đó mỗi $\\blacksquare$ ứng với cùng một số đơn vị $k$ ($k \\in \\mathbb{N}^*$). Biết nhóm $N_1$ có giá trị bằng $%d$:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % (val0, pic)
    p1 = (
        ('\\True Mỗi biểu tượng $\\blacksquare$ ứng với $k = %d$ đơn vị' % k,
         'Đúng. Nhóm $N_1$ có $%d$ biểu tượng $\\blacksquare$ ứng với $%d$ nên $k = %d : %d = %d$.' % (counts[0], val0, val0, counts[0], k)),
        ('Mỗi biểu tượng $\\blacksquare$ ứng với $k = %d$ đơn vị' % (k + 1),
         'Sai. Ta tính được $k = %d : %d = %d$.' % (val0, counts[0], k)),
    )
    p2 = (
        ('\\True Giá trị của nhóm $N_2$ bằng $%d$' % vals[1],
         'Đúng. Nhóm $N_2$ có $%d$ biểu tượng nên có giá trị $%d \\cdot %d = %d$.' % (counts[1], counts[1], k, vals[1])),
        ('Giá trị của nhóm $N_2$ bằng $%d$' % (vals[1] + k),
         'Sai. Nhóm $N_2$ có $%d$ biểu tượng nên giá trị bằng $%d \\cdot %d = %d$.' % (counts[1], counts[1], k, vals[1])),
    )
    diff_34 = abs(vals[2] - vals[3])
    p3 = (
        ('\\True Độ chênh lệch giá trị giữa hai nhóm $N_3$ và $N_4$ bằng $%d$' % diff_34,
         'Đúng. Hiệu số biểu tượng giữa $N_3$ và $N_4$ là $|%d - %d| = %d$, nhân $%d$ được $%d$.' % (counts[2], counts[3], abs(counts[2] - counts[3]), k, diff_34)),
        ('Độ chênh lệch giá trị giữa hai nhóm $N_3$ và $N_4$ bằng $%d$' % (diff_34 + k),
         'Sai. Chênh lệch đúng bằng $|%d - %d| \\cdot %d = %d$.' % (counts[2], counts[3], k, diff_34)),
    )
    p4 = (
        ('\\True Tổng giá trị của cả bốn nhóm bằng $%d$' % tot,
         'Đúng. Tổng số biểu tượng là $%d$, nên tổng giá trị là $%d \\cdot %d = %d$.' % (sum(counts), sum(counts), k, tot)),
        ('Tổng giá trị của cả bốn nhóm bằng $%d$' % (tot - k),
         'Sai. Tổng giá trị đúng bằng $%d \\cdot %d = %d$.' % (sum(counts), k, tot)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
