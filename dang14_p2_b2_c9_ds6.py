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



def _tikz_picto(rows, icon='circle', note='', w_lbl=2.1):
    n_rows = len(rows)
    max_icons = max(fc + (1 if hf else 0) for _, fc, hf in rows)
    w_tot = w_lbl + max(3, max_icons) * 0.56 + 0.35
    h_row = 0.62
    h_tot = n_rows * h_row
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
    ]
    for r in range(1, n_rows):
        y_line = r * h_row
        lines.append('\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (y_line, w_tot, y_line))
    for i, (lbl, fc, hf) in enumerate(rows):
        yc = h_tot - (i + 0.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, lbl))
        for j in range(fc):
            xc = w_lbl + 0.42 + j * 0.54
            if icon == 'circle':
                lines.append('\\fill[black] (%.2f,%.2f) circle (0.14);' % (xc, yc))
            elif icon == 'square':
                lines.append('\\fill[black] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - 0.13, yc - 0.13, xc + 0.13, yc + 0.13))
            else:
                lines.append('\\fill[black] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;' % (xc, yc + 0.14, xc - 0.14, yc - 0.12, xc + 0.14, yc - 0.12))
        if hf:
            xc = w_lbl + 0.42 + fc * 0.54
            lines.append('\\fill[black] (%.2f,%.2f) ++(90:0.14) arc (90:270:0.14) -- cycle;' % (xc, yc))
            lines.append('\\draw[line width=1pt] (%.2f,%.2f) circle (0.14);' % (xc, yc))
    if note:
        lines.append('\\node[below] at (%.2f,-0.12) {%s};' % (w_tot / 2.0, note))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang14_p2_b2_c9_ds6(self):
    k1 = random.choice([2, 3, 4, 5])
    k2 = 2 * k1
    # chon 2 hang chan, 2 hang le theo so luong bieu tuong ban dau
    c_even1 = random.choice([2, 4])
    c_even2 = random.choice([4, 6])
    c_odd1 = random.choice([3, 5])
    c_odd2 = random.choice([1, 3])
    counts1 = [c_even1, c_odd1, c_even2, c_odd2]
    lbls = ['$A$', '$B$', '$C$', '$D$']
    rows = [(lbls[i], counts1[i], False) for i in range(4)]
    pic = _tikz_picto(rows, icon='circle', note='(Mỗi $\\bullet$ ứng với $%d$ đơn vị)' % k1, w_lbl=1.6)
    vals = [c * k1 for c in counts1]
    tot = sum(vals)
    noidungcauhoi = 'Cho biểu đồ tranh ban đầu như hình dưới đây (mỗi $\\bullet$ ứng với $%d$ đơn vị):\\\\\n%s\nNếu vẽ lại biểu đồ tranh cho cùng bảng số liệu đó với quy ước mới mỗi biểu tượng ứng với $%d$ đơn vị (và dùng nửa biểu tượng ứng với $%d$ đơn vị nếu cần), xét tính đúng sai của các khẳng định sau:' % (k1, pic, k2, k1)
    p1 = (
        ('\\True Hàng $A$ trong biểu đồ mới chỉ cần vẽ đúng $%d$ biểu tượng nguyên' % (c_even1 // 2),
         'Đúng. Giá trị của $A$ là $%d$, nên khi đổi quy ước sang $%d$ thì cần $%d : %d = %d$ biểu tượng nguyên.' % (vals[0], k2, vals[0], k2, c_even1 // 2)),
        ('Hàng $A$ trong biểu đồ mới cần vẽ $%d$ biểu tượng nguyên' % c_even1,
         'Sai. Khi giá trị mỗi biểu tượng tăng gấp đôi lên $%d$, số biểu tượng của $A$ giảm một nửa còn $%d$.' % (k2, c_even1 // 2)),
    )
    p2 = (
        ('\\True Hàng $B$ trong biểu đồ mới cần vẽ $%d$ biểu tượng nguyên và $1$ nửa biểu tượng' % (c_odd1 // 2),
         'Đúng. Giá trị của $B$ là $%d = %d \\cdot %d + %d$, nên cần $%d$ biểu tượng nguyên và $1$ nửa biểu tượng.' % (vals[1], c_odd1 // 2, k2, k1, c_odd1 // 2)),
        ('Hàng $B$ trong biểu đồ mới chỉ cần dùng các biểu tượng nguyên' ,
         'Sai. Giá trị của $B$ là $%d$ không chia hết cho $%d$ nên phải dùng thêm $1$ nửa biểu tượng.' % (vals[1], k2)),
    )
    p3 = (
        ('\\True Tổng giá trị của cả bốn đối tượng $A, B, C, D$ không đổi và vẫn bằng $%d$' % tot,
         'Đúng. Việc thay đổi quy ước vẽ biểu đồ tranh không làm thay đổi số liệu thực tế của các đối tượng (tổng vẫn là $%d$).' % tot),
        ('Vì quy ước mới gấp đôi quy ước cũ nên tổng giá trị của cả bốn đối tượng cũng tăng gấp đôi thành $%d$' % (tot * 2),
         'Sai. Số liệu thực tế không đổi, chỉ có số biểu tượng cần vẽ trên biểu đồ giảm đi một nửa.'),
    )
    p4 = (
        ('\\True Trong biểu đồ mới có đúng $2$ hàng phải dùng đến nửa biểu tượng ($B$ và $D$)',
         'Đúng. Các giá trị của $B$ ($%d$) và $D$ ($%d$) chia $%d$ dư $%d$, còn $A$ và $C$ đều chia hết cho $%d$.' % (vals[1], vals[3], k2, k1, k2)),
        ('Tất cả $4$ hàng trong biểu đồ mới đều cần dùng đến nửa biểu tượng',
         'Sai. Hai hàng $A$ ($%d$) và $C$ ($%d$) chia hết cho $%d$ nên chỉ dùng biểu tượng nguyên.' % (vals[0], vals[2], k2)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
