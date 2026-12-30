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



def _tikz_negbar(labels, values, ticks, x_title='', y_title=''):
    n = len(labels)
    y_min = min(ticks)
    y_max = max(ticks)
    h_plot = 3.2
    sy = h_plot / float(y_max - y_min)
    y0 = -y_min * sy
    step_x = 1.15
    col_w = 0.52
    x_end = 0.8 + (n - 1) * step_x + 0.85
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
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (h_plot + 0.45, y_title))
    for i, (lbl, v) in enumerate(zip(labels, values)):
        xc = 0.8 + i * step_x
        yv = y0 + v * sy
        if v >= 0:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, y0, xc + col_w / 2.0, yv))
            lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, yv + 0.04, v))
        else:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, yv, xc + col_w / 2.0, y0))
            lines.append('\\node[below, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, yv - 0.04, v))
        lines.append('\\node[below] at (%.2f,-0.15) {%s};' % (xc, lbl))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang6_p1_b3_c9_ds6(self):
    v1 = random.choice([-10, -8, -6])
    v2 = random.choice([-4, -2])
    v3 = random.choice([4, 6])
    v4 = random.choice([-5, 8])
    vals = [v1, v2, v3, v4]
    random.shuffle(vals)
    lbls = ['$C_1$', '$C_2$', '$C_3$', '$C_4$']
    ticks = [-10, -5, 0, 5, 10]
    pic = _tikz_negbar(lbls, vals, ticks, x_title='Cột', y_title='Giá trị')
    t_idx = vals.index(min(vals))
    noidungcauhoi = 'Biểu đồ cột dưới đây biểu diễn bốn số nguyên tại $C_1, C_2, C_3, C_4$:\\\\\n%s\nTheo biểu đồ trên, giá trị tại cột %s là bao nhiêu?' % (pic, lbls[t_idx])
    da = '$%d$' % vals[t_idx]
    cands = [abs(vals[t_idx]), vals[t_idx] - 2, vals[t_idx] + 3, 0]
    wrongs = []
    for c in cands:
        if c != vals[t_idx] and c not in wrongs:
            wrongs.append(c)
    ds = ['$%d$' % w for w in wrongs[:3]]
    loigiai = 'Cột %s nằm hướng xuống dưới trục ngang, thể hiện số nguyên âm và có đầu cột ứng với giá trị $%d$.' % (lbls[t_idx], vals[t_idx])
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
