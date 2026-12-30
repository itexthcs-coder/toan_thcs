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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')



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


def bt_dang9_p3_b3_c9_ds6(self):
    vals_tbl = random.sample([15, 20, 25, 30, 35, 40], 4)
    bad1, bad2 = random.sample([0, 1, 2, 3], 2)
    d1 = random.choice([5, 10])
    d2 = random.choice([5, 10])
    vals_draw = list(vals_tbl)
    vals_draw[bad1] = vals_tbl[bad1] + d1 if vals_tbl[bad1] + d1 <= 45 else vals_tbl[bad1] - d1
    vals_draw[bad2] = vals_tbl[bad2] - d2 if vals_tbl[bad2] - d2 >= 5 else vals_tbl[bad2] + d2
    lbls = ['$A$', '$B$', '$C$', '$D$']
    ticks = [0, 10, 20, 30, 40, 50]
    pic = _tikz_bar(lbls, vals_draw, ticks, x_title='Nhóm', y_title='Giá trị', show_vals=False)
    diffs = [abs(vals_tbl[i] - vals_draw[i]) for i in range(4)]
    ans = sum(diffs)
    kq_str = str(ans)
    noidungcauhoi = (
        'Bảng thống kê chuẩn của bốn nhóm $A, B, C, D$ được cho như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Giá trị & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Khi biểu diễn bằng biểu đồ cột dưới đây, người vẽ đã vẽ sai chiều cao ở hai cột:\\\\\n%s\n'
        'Tính tổng độ chênh lệch tuyệt đối theo từng cột giữa chiều cao vẽ trên biểu đồ và giá trị chuẩn trên bảng.'
    ) % (vals_tbl[0], vals_tbl[1], vals_tbl[2], vals_tbl[3], pic)
    loigiai = 'Chiều cao bốn cột đọc từ biểu đồ là: $A = %d, B = %d, C = %d, D = %d$.\\\\\nHai cột vẽ sai là %s (lệch $|%d - %d| = %d$) và %s (lệch $|%d - %d| = %d$).\\\\\nTổng độ chênh lệch tuyệt đối là: $%d + %d = %d$. Vậy đáp án là $%d$.' % (vals_draw[0], vals_draw[1], vals_draw[2], vals_draw[3], lbls[bad1], vals_tbl[bad1], vals_draw[bad1], diffs[bad1], lbls[bad2], vals_tbl[bad2], vals_draw[bad2], diffs[bad2], diffs[bad1], diffs[bad2], ans, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
