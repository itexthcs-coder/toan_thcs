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



def _tikz_picto(rows, icon='circle', note=''):
    # rows: list of (label, full_count, half_flag)
    n_rows = len(rows)
    max_icons = max(fc + (1 if hf else 0) for _, fc, hf in rows)
    w_lbl = 1.9
    w_tot = w_lbl + max(3, max_icons) * 0.56 + 0.35
    h_row = 0.65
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
                lines.append('\\fill[black] (%.2f,%.2f) circle (0.15);' % (xc, yc))
            elif icon == 'square':
                lines.append('\\fill[black] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - 0.14, yc - 0.14, xc + 0.14, yc + 0.14))
            else:
                lines.append('\\fill[black] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;' % (xc, yc + 0.15, xc - 0.15, yc - 0.13, xc + 0.15, yc - 0.13))
        if hf:
            xc = w_lbl + 0.42 + fc * 0.54
            lines.append('\\fill[black] (%.2f,%.2f) ++(90:0.15) arc (90:270:0.15) -- cycle;' % (xc, yc))
            lines.append('\\draw[line width=1pt] (%.2f,%.2f) circle (0.15);' % (xc, yc))
    if note:
        lines.append('\\node[below] at (%.2f,-0.12) {%s};' % (w_tot / 2.0, note))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang19_p1_b2_c9_ds6(self):
    k = random.choice([2, 3, 5])
    lbls = ['Nhóm $A$', 'Nhóm $B$', 'Nhóm $C$', 'Nhóm $D$']
    icons_true = [random.randint(2, 5) for _ in range(4)]
    vals_tbl = [n * k for n in icons_true]
    bad_idx = random.randint(0, 3)
    icons_draw = list(icons_true)
    delta = random.choice([-1, 1])
    if icons_draw[bad_idx] + delta < 1:
        delta = 1
    icons_draw[bad_idx] += delta
    rows = [(lbls[i], icons_draw[i], False) for i in range(4)]
    pic = _tikz_picto(rows, icon='circle', note='(Mỗi $\\bullet$ ứng với $%d$ đơn vị)' % k)
    noidungcauhoi = (
        'Một bạn lập biểu đồ tranh để biểu diễn bảng thống kê sau đây:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số liệu & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '%s\n'
        'Biểu đồ tranh đã vẽ nhầm số biểu tượng ở nhóm nào?'
    ) % (vals_tbl[0], vals_tbl[1], vals_tbl[2], vals_tbl[3], pic)
    da = lbls[bad_idx]
    ds = [lbls[i] for i in range(4) if i != bad_idx]
    loigiai = 'Theo bảng thống kê, %s có số liệu là $%d$, nên phải vẽ $%d : %d = %d$ biểu tượng $\\bullet$. Tuy nhiên trên biểu đồ tranh lại vẽ $%d$ biểu tượng (ứng với $%d$). Vậy biểu đồ đã vẽ nhầm ở %s.' % (da, vals_tbl[bad_idx], vals_tbl[bad_idx], k, icons_true[bad_idx], icons_draw[bad_idx], icons_draw[bad_idx] * k, da)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
