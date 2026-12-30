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


def bt_dang14_p1_b2_c9_ds6(self):
    k = random.choice([3, 4, 5, 6, 8])
    counts = random.sample(range(2, 6), 3)
    s_icons = sum(counts)
    tot_val = s_icons * k
    lbls = ['$P$', '$Q$', '$R$']
    rows = [(lbls[i], counts[i], False) for i in range(3)]
    pic = _tikz_picto(rows, icon='triangle', note='(Chưa ghi giá trị quy đổi của $\\blacktriangle$)')
    noidungcauhoi = 'Biểu đồ tranh dưới đây biểu diễn số liệu của ba nhóm $P, Q, R$, trong đó tổng giá trị của cả ba nhóm bằng $%d$:\\\\\n%s\nHỏi mỗi biểu tượng $\\blacktriangle$ ứng với bao nhiêu đơn vị?' % (tot_val, pic)
    da = '$%d$ đơn vị' % k
    wrongs = []
    for c in [k + 1, max(1, k - 1), k + 2, s_icons]:
        if c != k and c not in wrongs:
            wrongs.append(c)
    ds = ['$%d$ đơn vị' % w for w in wrongs[:3]]
    loigiai = 'Tổng số biểu tượng $\\blacktriangle$ trên biểu đồ là: $%d + %d + %d = %d$.\\\\\nVì tổng giá trị của ba nhóm bằng $%d$ nên mỗi biểu tượng $\\blacktriangle$ ứng với: $%d : %d = %d$ (đơn vị).' % (counts[0], counts[1], counts[2], s_icons, tot_val, tot_val, s_icons, k)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
