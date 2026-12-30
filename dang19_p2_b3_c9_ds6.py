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



def _tikz_bar(labels, values, ticks, x_title='', y_title='', show_vals=True, q_idx=None, step_x=1.08, col_w=0.52):
    n = len(labels)
    max_y = max(ticks)
    h_plot = 3.0
    sy = h_plot / float(max_y)
    x_end = 0.75 + (n - 1) * step_x + 0.85
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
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


def bt_dang19_p2_b3_c9_ds6(self):
    # T2..T7 + CN=0; buoc chia 20: 60, 80, 100, 120, 40
    vals_6 = [random.choice([60, 80, 100, 120]) for _ in range(6)]
    while len(set(vals_6)) < 3 or vals_6.count(max(vals_6)) > 1:
        vals_6 = [random.choice([40, 60, 80, 100, 120]) for _ in range(6)]
    vals = vals_6 + [0]
    lbls = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']
    ticks = [0, 20, 40, 60, 80, 100, 120, 140]
    pic = _tikz_bar(lbls, vals, ticks, x_title='Ngày', y_title='Thời gian (phút)', show_vals=True, step_x=0.80, col_w=0.42)
    mx = max(vals_6)
    mx_d = lbls[vals.index(mx)]
    tot = sum(vals)
    add_cn = random.choice([40, 50, 60])
    noidungcauhoi = 'Biểu đồ cột dưới đây cho biết thời gian tự học ở nhà của bạn An trong bảy ngày một tuần (từ Thứ Hai đến Chủ nhật):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Bạn An dành thời gian tự học nhiều nhất vào ngày %s ($%d$ phút)' % (mx_d, mx),
         'Đúng. Trong tuần, cột %s cao nhất ứng với $%d$ phút.' % (mx_d, mx)),
        ('Bạn An tự học vào ngày Chủ nhật nhiều nhất trong tuần',
         'Sai. Chủ nhật có cột chiều cao bằng $0$ (bạn An không tự học ở nhà vào Chủ nhật).'),
    )
    p2 = (
        ('\\True Vào ngày Chủ nhật, thời gian tự học ở nhà của bạn An bằng $0$ phút',
         'Đúng. Trên trục ngang tại vị trí CN không có cột nào nhô lên, ứng với $0$ phút.'),
        ('Vào ngày Chủ nhật, bạn An tự học $20$ phút',
         'Sai. Thời gian tự học vào Chủ nhật bằng $0$ phút.'),
    )
    p3 = (
        ('\\True Tổng thời gian bạn An tự học ở nhà trong cả tuần là $%d$ phút' % tot,
         'Đúng. Tổng $7$ ngày là $%s + 0 = %d$ (phút).' % (' + '.join(str(x) for x in vals_6), tot)),
        ('Tổng thời gian bạn An tự học ở nhà trong cả tuần là $%d$ phút' % (tot + 30),
         'Sai. Tổng đúng là $%d$ phút.' % tot),
    )
    p4 = (
        ('\\True Nếu ngày Chủ nhật An học thêm $%d$ phút thì tổng thời gian tự học cả tuần sẽ tăng thành $%d$ phút' % (add_cn, tot + add_cn),
         'Đúng. Khi cộng thêm $%d$ phút vào Chủ nhật, tổng cả tuần là $%d + %d = %d$ phút.' % (add_cn, tot, add_cn, tot + add_cn)),
        ('Nếu ngày Chủ nhật An học $%d$ phút thì tổng cả tuần vẫn giữ nguyên là $%d$ phút' % (add_cn, tot),
         'Sai. Tổng cả tuần phải tăng thêm thành $%d$ phút.' % (tot + add_cn)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
