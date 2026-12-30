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

def bt_dang14_p4_b3_c9_ds6(self):
    step = random.choice([6, 8, 10])
    while True:
        ks = random.sample(range(2, 7), 4)
        vals = [k * step for k in ks]
        if math.gcd(math.gcd(vals[0], vals[1]), math.gcd(vals[2], vals[3])) == step:
            break
    # Pick 4th value? No, keep all exact multiples for clean GCD analysis, plus compute rounded avg over 5th or over 3/4
    # Actually let's add a 5th bar = mid-step (step // 2 + k*step) so part (a) finds GCD of the 4 round bars and part (b) rounds avg of 5 bars!
    mid = random.randint(2, 5) * step + step // 2
    all_vals = vals + [mid]
    random.shuffle(all_vals)
    lbls = ['$N_1$', '$N_2$', '$N_3$', '$N_4$', '$N_5$']
    top_tick = ((max(all_vals) + step - 1) // step + 1) * step
    ticks = [i * step for i in range(top_tick // step + 1)]
    pic = _tikz_bar(lbls, all_vals, ticks, x_title='Nhóm', y_title='Giá trị', show_vals=True, step_x=1.02)
    tot = sum(all_vals)
    avg_dec = (Decimal(tot) / Decimal(5)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    tot_ints = sum(vals)
    noidungcauhoi = (
        'Quan sát biểu đồ cột dưới đây gồm năm nhóm $N_1, N_2, N_3, N_4, N_5$ (trục đứng chia vạch cách đều nhau $%d$ đơn vị):\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm ước chung lớn nhất của bốn giá trị chia hết cho $%d$ trên biểu đồ và cho biết mỗi cột tương ứng có độ cao bằng bao nhiêu khoảng chia trục đứng.\n'
        '\\item Tính trung bình cộng của cả năm nhóm (làm tròn đến hàng phần mười).\n'
        '\\end{enumEX}'
    ) % (step, pic, step)
    idx_mid = all_vals.index(mid)
    four_vals = [v for i, v in enumerate(all_vals) if i != idx_mid]
    div_s = ', '.join('%d : %d = %d' % (v, step, v // step) for v in four_vals)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bốn giá trị là bội của $%d$ gồm $%d, %d, %d, %d$. Ta có $\\text{ƯCLN}(%d, %d, %d, %d) = %d$.\\\\\n'
        'Số khoảng chia của bốn cột đó lần lượt là: $%s$ (khoảng), tổng cộng $%d$ khoảng chia. Cột còn lại ($%s$) cao $%d$ đơn vị, ứng với $%s$ khoảng chia.\n'
        '\\item Tổng cả năm nhóm là: $%s = %d$.\\\\\n'
        'Trung bình cộng của cả năm nhóm là: $%d : 5 = %s$.\n'
        '\\end{enumEX}'
    ) % (
        step, four_vals[0], four_vals[1], four_vals[2], four_vals[3],
        four_vals[0], four_vals[1], four_vals[2], four_vals[3], step,
        div_s, tot_ints // step, lbls[idx_mid].strip('$'), mid,
        _fmt_dec(Decimal(mid) / Decimal(step)),
        ' + '.join(str(v) for v in all_vals), tot, tot, _fmt_dec(avg_dec)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
