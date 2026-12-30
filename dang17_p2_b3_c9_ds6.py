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


def bt_dang17_p2_b3_c9_ds6(self):
    # Mèo, Voi, Nai, Thỏ, Sóc, Ngựa vằn (6 loài, Sóc chậm nhất, Nai/Ngựa vằn nhanh, Thỏ ~ 2 lần Sóc)
    v_soc = random.choice([12, 14, 15])
    v_tho = 2 * v_soc + random.choice([2, 4, 6])
    v_meo = random.randint(25, 32)
    v_voi = random.randint(22, 26)
    v_nai = random.choice([45, 48])
    v_ngua = random.choice([38, 40, 42])
    vals = [v_meo, v_voi, v_nai, v_tho, v_soc, v_ngua]
    lbls = ['Mèo', 'Voi', 'Nai', 'Thỏ', 'Sóc', 'Ngựa']
    ticks = [0, 10, 20, 30, 40, 50]
    pic = _tikz_bar(lbls, vals, ticks, x_title='Loài', y_title='Tốc độ (dặm/giờ)', show_vals=True, step_x=0.92, col_w=0.45)
    in_40_49 = [lbls[i] for i, v in enumerate(vals) if 40 <= v <= 49]
    noidungcauhoi = 'Biểu đồ cột dưới đây cho biết tốc độ chạy tối đa của sáu loài động vật (đơn vị: dặm/giờ):\\\\\n%s\nXét tính đúng sai của các nhận định sau:' % pic
    p1 = (
        ('\\True Trong sáu loài trên, Nai chạy nhanh nhất ($%d$ dặm/giờ) và Sóc chạy chậm nhất ($%d$ dặm/giờ)' % (v_nai, v_soc),
         'Đúng. Nai có cột cao nhất ($%d$) và Sóc có cột thấp nhất ($%d$).' % (v_nai, v_soc)),
        ('Sóc là loài chạy nhanh nhất trong biểu đồ trên',
         'Sai. Sóc có tốc độ nhỏ nhất ($%d$ dặm/giờ), còn Nai chạy nhanh nhất ($%d$ dặm/giờ).' % (v_soc, v_nai)),
    )
    p2 = (
        ('\\True Tốc độ tối đa của Thỏ ($%d$ dặm/giờ) lớn hơn gấp đôi tốc độ tối đa của Sóc ($%d$ dặm/giờ)' % (v_tho, v_soc),
         'Đúng. Gấp đôi tốc độ của Sóc là $2 \\cdot %d = %d < %d$.' % (v_soc, 2 * v_soc, v_tho)),
        ('Tốc độ tối đa của Mèo lớn hơn tốc độ tối đa của Nai',
         'Sai. Mèo đạt $%d$ dặm/giờ, chậm hơn Nai ($%d$ dặm/giờ).' % (v_meo, v_nai)),
    )
    p3 = (
        ('\\True Có đúng $%d$ loài có tốc độ tối đa từ $40$ đến $49$ dặm/giờ' % len(in_40_49),
         'Đúng. Các loài đạt từ $40$ đến $49$ dặm/giờ gồm: %s (%d loài).' % (', '.join(in_40_49), len(in_40_49))),
        ('Cả sáu loài đều có tốc độ tối đa từ $20$ dặm/giờ trở lên',
         'Sai. Sóc có tốc độ $%d < 20$ dặm/giờ.' % v_soc),
    )
    p4 = (
        ('\\True Hiệu tốc độ giữa loài nhanh nhất và loài chậm nhất bằng $%d$ dặm/giờ' % (v_nai - v_soc),
         'Đúng. Hiệu tốc độ là $%d - %d = %d$ (dặm/giờ).' % (v_nai, v_soc, v_nai - v_soc)),
        ('Trong biểu đồ trên, Voi chạy nhanh hơn Ngựa vằn',
         'Sai. Voi chạy $%d$ dặm/giờ, chậm hơn Ngựa ($%d$ dặm/giờ).' % (v_voi, v_ngua)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
