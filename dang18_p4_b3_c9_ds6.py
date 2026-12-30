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

def bt_dang18_p4_b3_c9_ds6(self):
    y0 = random.randint(170, 200)
    g1 = random.randint(8, 15)
    g2 = random.randint(10, 18)
    g3 = random.randint(12, 22)
    vals = [y0, y0 + g1, y0 + g1 + g2, y0 + g1 + g2 + g3]
    tot = sum(vals)
    years = ['2020', '2021', '2022', '2023']
    ticks = [0, 50, 100, 150, 200, 250]
    pic_q = _tikz_bar(years, vals, ticks, x_title='Năm', y_title='Tỉ đô la', show_vals=True, q_idx=0, step_x=1.15)
    pic_full = _tikz_bar(years, vals, ticks, x_title='Năm', y_title='Tỉ đô la', show_vals=True, step_x=1.15)
    pct_inc = (Decimal(vals[3] - vals[0]) * Decimal(100) / Decimal(vals[0])).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    op_inc = '=' if ((vals[3] - vals[0]) * 1000) % vals[0] == 0 else '\\approx'
    known3 = vals[1] + vals[2] + vals[3]
    noidungcauhoi = (
        'Biểu đồ cột dưới đây cho biết giá trị tổng sản phẩm (tỉ đô la) của một quốc gia trong giai đoạn $2020$--$2023$, trong đó cột năm $2020$ tạm ghi dấu $?$:\\\\\n%s\n'
        'Biết tổng giá trị cả bốn năm là $%d$ tỉ đô la.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm giá trị thích hợp thay cho dấu $?$ và nhận xét xu hướng thay đổi tổng sản phẩm từ năm $2020$ đến năm $2023$.\n'
        '\\item Hoàn thiện lại biểu đồ cột và tính tỉ lệ phần trăm tăng trưởng từ năm $2020$ đến năm $2023$ (làm tròn đến hàng phần mười).\n'
        '\\end{enumEX}'
    ) % (pic_q, tot)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng giá trị của ba năm $2021, 2022, 2023$ là: $%d + %d + %d = %d$ (tỉ đô la).\\\\\n'
        'Giá trị năm $2020$ (thay cho dấu $?$) là: $%d - %d = %d$ (tỉ đô la).\\\\\n'
        'Nhận xét: Qua các năm từ $2020$ đến $2023$ ($%d < %d < %d < %d$), tổng sản phẩm liên tục tăng đều qua từng năm.\n'
        '\\item Biểu đồ cột sau khi hoàn thiện:\\\\\n%s\n'
        'Mức tăng từ năm $2020$ đến năm $2023$ là: $%d - %d = %d$ (tỉ đô la).\\\\\n'
        'Tỉ lệ phần trăm tăng trưởng là: $\\dfrac{%d}{%d} \\cdot 100\\%% %s %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (
        vals[1], vals[2], vals[3], known3, tot, known3, vals[0],
        vals[0], vals[1], vals[2], vals[3], pic_full,
        vals[3], vals[0], vals[3] - vals[0],
        vals[3] - vals[0], vals[0], op_inc, _fmt_dec(pct_inc)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
