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


def bt_dang15_p2_b3_c9_ds6(self):
    v1 = [random.randint(8, 16), random.randint(10, 18), random.randint(6, 15)]
    v2 = [random.randint(25, 45), random.randint(20, 40), random.randint(30, 48)]
    lbls = ['$X$', '$Y$', '$Z$']
    pic1 = _tikz_bar(lbls, v1, [0, 5, 10, 15, 20], x_title='Nhóm', y_title='Tập I', show_vals=True)
    pic2 = _tikz_bar(lbls, v2, [0, 10, 20, 30, 40, 50], x_title='Nhóm', y_title='Tập II', show_vals=True)
    t1, t2 = sum(v1), sum(v2)
    noidungcauhoi = 'Cho hai biểu đồ cột của Tập $I$ (thang $0$ đến $20$) và Tập $II$ (thang $0$ đến $50$):\\\\\n%s\n%s\nXét tính đúng sai của các khẳng định sau:' % (pic1, pic2)
    p1 = (
        ('\\True Dù hai cột trên hai biểu đồ có thể có độ cao hình vẽ xấp xỉ nhau, giá trị của $X$ ở Tập $II$ ($%d$) luôn lớn hơn ở Tập $I$ ($%d$)' % (v2[0], v1[0]),
         'Đúng. Do hai trục đứng dùng hai thang chia khác nhau ($20$ và $50$), ta phải đối chiếu số liệu cụ thể $%d > %d$.' % (v2[0], v1[0])),
        ('Vì trên hình vẽ cột $X$ của Tập $I$ cao xấp xỉ cột $X$ của Tập $II$ nên giá trị của chúng bằng nhau',
         'Sai. Hai biểu đồ có thang chia trục đứng khác nhau nên không thể so sánh trực tiếp chiều cao hình vẽ; thực tế $%d < %d$.' % (v1[0], v2[0])),
    )
    p2 = (
        ('\\True Tổng giá trị của Tập $I$ là $%d$ và của Tập $II$ là $%d$' % (t1, t2),
         'Đúng. Tập $I$ có tổng $%d + %d + %d = %d$; Tập $II$ có tổng $%d + %d + %d = %d$.' % (v1[0], v1[1], v1[2], t1, v2[0], v2[1], v2[2], t2)),
        ('Tổng giá trị của Tập $II$ chỉ bằng $%d$' % (t2 - 15),
         'Sai. Tổng đúng của Tập $II$ là $%d$.' % t2),
    )
    p3 = (
        ('\\True Độ chênh lệch giữa $Y$ của Tập $II$ và $Y$ của Tập $I$ bằng $%d$' % (v2[1] - v1[1]),
         'Đúng. Chênh lệch là $%d - %d = %d$.' % (v2[1], v1[1], v2[1] - v1[1])),
        ('Tổng của $Z$ ở cả hai tập bằng $%d$' % (v1[2] + v2[2] + 5),
         'Sai. Tổng $Z$ ở hai tập là $%d + %d = %d$.' % (v1[2], v2[2], v1[2] + v2[2])),
    )
    p4 = (
        ('\\True Tổng cả hai tập hợp $I$ và $II$ gộp lại bằng $%d$' % (t1 + t2),
         'Đúng. Tổng hai tập là $%d + %d = %d$.' % (t1, t2, t1 + t2)),
        ('Giá trị lớn nhất của Tập $I$ lớn hơn giá trị nhỏ nhất của Tập $II$',
         'Sai. Lớn nhất của Tập $I$ là $%d$, nhỏ nhất của Tập $II$ là $%d$ (vẫn nhỏ hơn).' % (max(v1), min(v2))) if max(v1) < min(v2) else ('Giá trị nhỏ nhất của Tập $II$ bằng $%d$' % (min(v2) - 4), 'Sai. Nhỏ nhất của Tập $II$ là $%d$.' % min(v2)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
