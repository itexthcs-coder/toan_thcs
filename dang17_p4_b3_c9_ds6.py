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

def bt_dang17_p4_b3_c9_ds6(self):
    animals = ['Mèo', 'Voi', 'Nai', 'Thỏ', 'Sóc', 'Ngựa vằn']
    base_s = [30, 25, 45, 35, 12, 40]
    while True:
        deltas = [random.choice([-2, 0, 2]) for _ in range(6)]
        vals = [base_s[i] + deltas[i] for i in range(6)]
        vals[2] = random.choice([45, 48, 50])
        vals[4] = random.choice([12, 14, 15])
        vals[3] = 2 * vals[4] + random.choice([6, 8, 10])
        if len(set(vals)) == 6 and max(vals) == vals[2] and min(vals) == vals[4]:
            break
    ticks = [0, 10, 20, 30, 40, 50]
    pic = _tikz_bar(animals, vals, ticks, x_title='Loài vật', y_title='Tốc độ (dặm/giờ)', show_vals=True, step_x=1.22, col_w=0.48)
    mx = max(vals)
    mn = min(vals)
    mx_a = animals[vals.index(mx)]
    mn_a = animals[vals.index(mn)]
    km_mx = (Decimal(mx) * Decimal('1.609')).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    km_mn = (Decimal(mn) * Decimal('1.609')).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    in_30_40 = [animals[i] for i in range(6) if 30 <= vals[i] <= 40]
    noidungcauhoi = (
        'Biểu đồ cột dưới đây cho biết tốc độ tối đa (tính theo đơn vị dặm/giờ, biết $1\\text{ dặm} = 1,609\\text{ km}$) của sáu loài động vật:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong hai nhận xét sau, nhận xét nào đúng, nhận xét nào sai? Vì sao?\\\\\n'
        '\\quad (1) Sóc là loài chạy nhanh nhất trong biểu đồ trên.\\\\\n'
        '\\quad (2) Các loài có tốc độ tối đa từ $30$ đến $40$ dặm/giờ gồm: %s.\n'
        '\\item Quy đổi tốc độ tối đa của loài chạy nhanh nhất và loài chạy chậm nhất sang đơn vị km/giờ (làm tròn kết quả đến chữ số thập phân thứ nhất).\n'
        '\\end{enumEX}'
    ) % (pic, ', '.join(in_30_40))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Nhận xét (1) \\textbf{sai}: Sóc có tốc độ $%d$ dặm/giờ là loài chậm nhất; loài chạy nhanh nhất là %s ($%d$ dặm/giờ).\\\\\n'
        '- Nhận xét (2) \\textbf{đúng}: đối chiếu số liệu các cột thuộc đoạn từ $30$ đến $40$ dặm/giờ đúng là: %s.\n'
        '\\item Tốc độ tối đa của loài chạy nhanh nhất (%s) theo km/giờ là:\\\\\n'
        '$%d \\cdot 1,609 = %s \\approx %s\\text{ (km/giờ)}$.\\\\\n'
        'Tốc độ tối đa của loài chạy chậm nhất (%s) theo km/giờ là:\\\\\n'
        '$%d \\cdot 1,609 = %s \\approx %s\\text{ (km/giờ)}$.\n'
        '\\end{enumEX}'
    ) % (
        mn, mx_a, mx,
        ', '.join('%s (%d)' % (a, vals[animals.index(a)]) for a in in_30_40),
        mx_a, mx, _fmt_dec(Decimal(mx) * Decimal('1.609')), _fmt_dec(km_mx),
        mn_a, mn, _fmt_dec(Decimal(mn) * Decimal('1.609')), _fmt_dec(km_mn)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
