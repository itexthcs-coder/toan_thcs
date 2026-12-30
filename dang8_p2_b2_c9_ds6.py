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


def bt_dang8_p2_b2_c9_ds6(self):
    k = random.choice([2, 3, 5])
    true_icons = [random.randint(2, 5) for _ in range(4)]
    vals_tbl = [n * k for n in true_icons]
    bad1, bad2 = random.sample([0, 1, 2, 3], 2)
    draw_icons = list(true_icons)
    draw_icons[bad1] = true_icons[bad1] + 1
    draw_icons[bad2] = max(1, true_icons[bad2] - 1)
    if draw_icons[bad2] == true_icons[bad2]:
        draw_icons[bad2] = true_icons[bad2] + 2
    lbls = ['$X$', '$Y$', '$Z$', '$T$']
    rows = [(lbls[i], draw_icons[i], False) for i in range(4)]
    pic = _tikz_picto(rows, icon='circle', note='(Mỗi $\\bullet$ ứng với $%d$ đơn vị)' % k, w_lbl=1.6)
    good_indices = [i for i in range(4) if i not in (bad1, bad2)]
    g_i = good_indices[0]
    sum_tbl = sum(vals_tbl)
    sum_pic = sum(draw_icons) * k
    noidungcauhoi = (
        'Bảng thống kê dưới đây ghi số liệu chuẩn của bốn nhóm $X, Y, Z, T$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $X$ & $Y$ & $Z$ & $T$ \\\\\n'
        '\\hline\n'
        'Số liệu & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Một biểu đồ tranh được vẽ lại như sau (có thể có sai sót):\\\\\n%s\n'
        'Xét tính đúng sai của các khẳng định sau khi đối chiếu bảng với biểu đồ tranh:'
    ) % (vals_tbl[0], vals_tbl[1], vals_tbl[2], vals_tbl[3], pic)
    p1 = (
        ('\\True Hàng của nhóm %s trên biểu đồ tranh được vẽ đúng số biểu tượng ($%d$ biểu tượng)' % (lbls[g_i], true_icons[g_i]),
         'Đúng. Nhóm %s có số liệu $%d = %d \\cdot %d$, đúng bằng $%d$ biểu tượng đã vẽ.' % (lbls[g_i], vals_tbl[g_i], true_icons[g_i], k, draw_icons[g_i])),
        ('Hàng của nhóm %s trên biểu đồ tranh đã vẽ sai số biểu tượng' % lbls[g_i],
         'Sai. Nhóm %s vẽ $%d$ biểu tượng ứng với $%d$, khớp với bảng thống kê.' % (lbls[g_i], draw_icons[g_i], vals_tbl[g_i])),
    )
    p2 = (
        ('\\True Hàng của nhóm %s đã bị vẽ thừa so với bảng thống kê ($%d$ biểu tượng thay vì $%d$)' % (lbls[bad1], draw_icons[bad1], true_icons[bad1]),
         'Đúng. Số liệu của %s là $%d$ chỉ cần $%d$ biểu tượng nhưng biểu đồ vẽ $%d$ biểu tượng.' % (lbls[bad1], vals_tbl[bad1], true_icons[bad1], draw_icons[bad1])),
        ('Hàng của nhóm %s trên biểu đồ tranh đã vẽ đúng' % lbls[bad1],
         'Sai. Nhóm %s vẽ $%d$ biểu tượng (ứng $%d$), trong khi bảng thống kê ghi $%d$.' % (lbls[bad1], draw_icons[bad1], draw_icons[bad1] * k, vals_tbl[bad1])),
    )
    p3 = (
        ('\\True Để sửa đúng hàng của nhóm %s, ta cần biểu diễn bằng $%d$ biểu tượng $\\bullet$' % (lbls[bad2], true_icons[bad2]),
         'Đúng. Nhóm %s có số liệu $%d$ nên số biểu tượng đúng là $%d : %d = %d$.' % (lbls[bad2], vals_tbl[bad2], vals_tbl[bad2], k, true_icons[bad2])),
        ('Hàng của nhóm %s biểu diễn đúng giá trị $%d$' % (lbls[bad2], vals_tbl[bad2]),
         'Sai. Hàng %s hiện vẽ $%d$ biểu tượng (ứng $%d \\neq %d$).' % (lbls[bad2], draw_icons[bad2], draw_icons[bad2] * k, vals_tbl[bad2])),
    )
    if sum_tbl == sum_pic:
        p4 = (
            ('\\True Tổng giá trị đọc từ biểu đồ tranh vô tình vẫn bằng tổng của bảng thống kê là $%d$ dù có hai hàng vẽ nhầm' % sum_tbl,
             'Đúng. Tổng biểu đồ là $%d$, bằng tổng bảng thống kê $%d$ do một hàng thừa $1$ và một hàng thiếu $1$.' % (sum_pic, sum_tbl)),
            ('Vì tổng giá trị đọc từ biểu đồ tranh bằng $%d$ nên cả bốn hàng đều vẽ chính xác' % sum_pic,
             'Sai. Dù tổng bằng $%d$ nhưng hai hàng %s và %s đã vẽ sai so với bảng.' % (sum_pic, lbls[bad1], lbls[bad2])),
        )
    else:
        diff_s = abs(sum_tbl - sum_pic)
        p4 = (
            ('\\True Tổng giá trị đọc từ biểu đồ tranh sai lệch đúng $%d$ đơn vị so với tổng ở bảng thống kê' % diff_s,
             'Đúng. Tổng ở bảng là $%d$, tổng trên biểu đồ là $%d$, chênh lệch $%d$ đơn vị.' % (sum_tbl, sum_pic, diff_s)),
            ('Tổng giá trị đọc từ biểu đồ tranh khớp hoàn toàn với tổng $%d$ của bảng thống kê' % sum_tbl,
             'Sai. Tổng đọc từ biểu đồ là $%d \\neq %d$.' % (sum_pic, sum_tbl)),
        )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
