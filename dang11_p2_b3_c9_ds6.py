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


def bt_dang11_p2_b3_c9_ds6(self):
    vals_tbl = random.sample([15, 20, 25, 30, 35, 40], 4)
    bad1, bad2 = random.sample([0, 1, 2, 3], 2)
    vals_draw = list(vals_tbl)
    vals_draw[bad1] = vals_tbl[bad1] + 5
    vals_draw[bad2] = max(5, vals_tbl[bad2] - 5)
    good_i = [i for i in range(4) if i not in (bad1, bad2)][0]
    lbls = ['$A$', '$B$', '$C$', '$D$']
    ticks = [0, 10, 20, 30, 40, 50]
    pic = _tikz_bar(lbls, vals_draw, ticks, x_title='Nhóm', y_title='Giá trị', show_vals=False)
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
        'Một biểu đồ cột được vẽ lại như sau (có thể có sai sót):\\\\\n%s\n'
        'Xét tính đúng sai của các khẳng định sau khi đối chiếu bảng với biểu đồ cột:'
    ) % (vals_tbl[0], vals_tbl[1], vals_tbl[2], vals_tbl[3], pic)
    p1 = (
        ('\\True Cột %s được vẽ chính xác với chiều cao bằng $%d$' % (lbls[good_i], vals_tbl[good_i]),
         'Đúng. Đỉnh cột %s ngang đúng vạch $%d$, khớp với bảng thống kê.' % (lbls[good_i], vals_tbl[good_i])),
        ('Cột %s đã bị vẽ sai chiều cao' % lbls[good_i],
         'Sai. Cột %s được vẽ đúng chiều cao $%d$.' % (lbls[good_i], vals_tbl[good_i])),
    )
    p2 = (
        ('\\True Cột %s đang được vẽ cao hơn $5$ đơn vị so với bảng ($%d$ thay vì $%d$)' % (lbls[bad1], vals_draw[bad1], vals_tbl[bad1]),
         'Đúng. Đỉnh cột %s đang ở $%d$, lớn hơn $%d$ đúng $5$ đơn vị.' % (lbls[bad1], vals_draw[bad1], vals_tbl[bad1])),
        ('Cột %s được vẽ khớp hoàn toàn với bảng thống kê' % lbls[bad1],
         'Sai. Cột %s đang vẽ là $%d$, trong khi bảng ghi $%d$.' % (lbls[bad1], vals_draw[bad1], vals_tbl[bad1])),
    )
    p3 = (
        ('\\True Cột %s đang bị vẽ thấp hơn so với số liệu chuẩn $%d$ trong bảng' % (lbls[bad2], vals_tbl[bad2]),
         'Đúng. Cột %s chỉ cao $%d$ thay vì $%d$.' % (lbls[bad2], vals_draw[bad2], vals_tbl[bad2])),
        ('Có duy nhất một cột trên biểu đồ bị vẽ sai',
         'Sai. Có tới hai cột bị vẽ sai là %s và %s.' % (lbls[bad1], lbls[bad2])),
    )
    tot_tbl = sum(vals_tbl)
    tot_draw = sum(vals_draw)
    p4 = (
        ('\\True Tổng chiều cao bốn cột đang vẽ vẫn bằng $%d$ (bằng tổng trong bảng) do một cột thừa $5$ và một cột thiếu $5$' % tot_tbl,
         'Đúng. Tổng trên biểu đồ là $%d$, bằng tổng bảng $%d$, nhưng vẫn có hai cột vẽ sai.' % (tot_draw, tot_tbl)),
        ('Vì tổng bốn cột đọc được từ biểu đồ vẫn bằng $%d$ nên biểu đồ đã vẽ đúng hoàn toàn' % tot_draw,
         'Sai. Hai cột %s và %s bị vẽ sai lệch dù tổng vô tình bù trừ cho nhau.' % (lbls[bad1], lbls[bad2])),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
