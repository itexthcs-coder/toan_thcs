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

def _tikz_negbar(labels, values, ticks, x_title='', y_title='', step_x=1.22, scale=1.0):
    n = len(labels)
    y_min = min(ticks)
    y_max = max(ticks)
    h_plot = 3.2
    sy = h_plot / float(y_max - y_min)
    y0 = -y_min * sy
    col_w = 0.52
    x_end = 0.8 + (n - 1) * step_x + 0.85
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=%.2f, font=\\footnotesize, line join=round, line cap=round, >=stealth]' % scale,
    ]
    for t in ticks:
        yt = y0 + t * sy
        if t != 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, t))
    lines.append('\\draw[->, line width=1pt] (0,%.2f)--(%.2f,%.2f) node[right] {%s};' % (y0, x_end, y0, x_title))
    lines.append('\\draw[->, line width=1pt] (0,-0.12)--(0,%.2f) node[above] {%s};' % (h_plot + 0.45, y_title))
    for i, (lbl, v) in enumerate(zip(labels, values)):
        xc = 0.8 + i * step_x
        yv = y0 + v * sy
        if v >= 0:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, y0, xc + col_w / 2.0, yv))
            lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, yv + 0.04, v))
        else:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, yv, xc + col_w / 2.0, y0))
            lines.append('\\node[below, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, yv - 0.04, v))
        lines.append('\\node[below] at (%.2f,-0.48) {%s};' % (xc, lbl))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang5_p4_b3_c9_ds6(self):
    while True:
        v1 = random.choice([-12, -10, -8, -6])
        v2 = random.choice([-5, -4, -3, -2])
        v3 = random.choice([4, 6, 8, 10])
        v4 = random.choice([5, 7, 9, 12])
        vals = [v1, v2, v3, v4]
        tot = sum(vals)
        if tot % 4 == 0 and tot != 0:
            break
    random.shuffle(vals)
    lbls = ['$X_1$', '$X_2$', '$X_3$', '$X_4$']
    ticks = [-12, -8, -4, 0, 4, 8, 12]
    pic = _tikz_negbar(lbls, vals, ticks, x_title='Nhóm', y_title='Giá trị')
    mean_v = tot // 4
    mx, mn = max(vals), min(vals)
    rng = mx - mn
    noidungcauhoi = (
        'Cho biểu đồ cột biểu diễn các số nguyên của bốn nhóm $X_1, X_2, X_3, X_4$ như sau:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê các giá trị trên và cho biết các cột nằm phía dưới trục ngang biểu diễn loại số nào.\n'
        '\\item Tính tổng đại số, giá trị trung bình cộng của cả bốn nhóm và hiệu giữa giá trị lớn nhất với giá trị nhỏ nhất.\n'
        '\\end{enumEX}'
    ) % pic
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các cột nằm phía dưới trục ngang (gốc $0$) biểu diễn các số nguyên âm; các cột hướng lên trên trục ngang biểu diễn các số nguyên dương. Bảng thống kê:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $X_1$ & $X_2$ & $X_3$ & $X_4$ \\\\\n'
        '\\hline\n'
        'Giá trị & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Tổng đại số của bốn nhóm là: $(%d) + (%d) + (%d) + (%d) = %d$.\\\\\n'
        'Giá trị trung bình cộng là: $(%d) : 4 = %d$.\\\\\n'
        'Hiệu giữa giá trị lớn nhất ($%d$) và giá trị nhỏ nhất ($%d$) là: $%d - (%d) = %d$.\n'
        '\\end{enumEX}'
    ) % (vals[0], vals[1], vals[2], vals[3], vals[0], vals[1], vals[2], vals[3], tot, tot, mean_v, mx, mn, mx, mn, rng)
    return _p4_wrap(noidungcauhoi, loigiai)
