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

def bt_dang20_p4_b3_c9_ds6(self):
    days = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']
    day_full = ['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy', 'Chủ nhật']
    study_6 = [random.choice([60, 70, 80, 90, 100, 110, 120]) for _ in range(6)]
    # Make sure unique max
    mx_i = random.randint(0, 5)
    study_6[mx_i] = 120
    for j in range(6):
        if j != mx_i and study_6[j] == 120:
            study_6[j] = 100
    zero_idx = random.choice([5, 6])
    vals = list(study_6)
    vals.insert(zero_idx, 0)
    ticks = [0, 20, 40, 60, 80, 100, 120, 140]
    pic = _tikz_bar(days, vals, ticks, x_title='Ngày', y_title='Thời gian (phút)', show_vals=True, step_x=0.88, col_w=0.44)
    tot = sum(vals)
    hrs, mins = tot // 60, tot % 60
    mx = max(vals)
    mx_name = day_full[vals.index(mx)]
    zero_name = day_full[zero_idx]
    add_zero = random.choice([40, 50, 60])
    target_avg = ((tot + add_zero) // 7 + random.choice([10, 15]))
    target_avg = ((target_avg + 9) // 10) * 10
    target_tot = target_avg * 7
    extra_needed = target_tot - (tot + add_zero)
    noidungcauhoi = (
        'Biểu đồ cột dưới đây ghi lại thời gian tự học ở nhà (đơn vị: phút) của một học sinh trong cả tuần từ Thứ Hai (T2) đến Chủ nhật (CN):\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê thời gian tự học từng ngày trong tuần, chỉ ra ngày học nhiều nhất và ngày không tự học ở nhà.\n'
        '\\item Tính tổng thời gian tự học trong tuần (đổi sang giờ và phút). Nếu vào %s bạn đó dành $%d$ phút để tự học và đặt mục tiêu trung bình cả tuần đạt $%d$ phút/ngày thì sáu ngày còn lại cần tăng thêm tổng cộng bao nhiêu phút?\n'
        '\\end{enumEX}'
    ) % (pic, zero_name, add_zero, target_avg)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng thống kê thời gian tự học ở nhà trong tuần:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|c|}\n'
        '\\hline\n'
        'Ngày & T2 & T3 & T4 & T5 & T6 & T7 & CN \\\\\n'
        '\\hline\n'
        'Thời gian (phút) & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Ngày tự học nhiều nhất là %s ($%d$ phút); ngày không tự học ở nhà là %s ($0$ phút).\n'
        '\\item Tổng thời gian tự học trong tuần là: $%s = %d$ (phút) $= %d$ giờ $%d$ phút.\\\\\n'
        'Để trung bình cả $7$ ngày đạt $%d$ phút/ngày thì tổng thời gian mục tiêu cần có là: $%d \\cdot 7 = %d$ (phút).\\\\\n'
        'Nếu %s học $%d$ phút thì tổng thời gian khi đó là $%d + %d = %d$ (phút), vậy sáu ngày còn lại cần tăng thêm tổng cộng: $%d - %d = %d$ (phút).\n'
        '\\end{enumEX}'
    ) % (
        vals[0], vals[1], vals[2], vals[3], vals[4], vals[5], vals[6],
        mx_name, mx, zero_name,
        ' + '.join(str(v) for v in vals), tot, hrs, mins,
        target_avg, target_avg, target_tot,
        zero_name, add_zero, tot, add_zero, tot + add_zero, target_tot, tot + add_zero, extra_needed
    )
    return _p4_wrap(noidungcauhoi, loigiai)
