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


def bt_dang9_p2_b2_c9_ds6(self):
    rows_data = [(random.randint(2, 4), random.randint(1, 3), random.randint(1, 2)) for _ in range(4)]
    lbls = ['Đợt $1$', 'Đợt $2$', 'Đợt $3$', 'Đợt $4$']
    h_row = 0.62
    h_tot = 4 * h_row
    w_lbl = 1.65
    max_len = max(sum(r) for r in rows_data)
    w_tot = w_lbl + max_len * 0.44 + 0.35
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
    ]
    for r in range(1, 4):
        lines.append('\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (r * h_row, w_tot, r * h_row))
    for i, (na, nb, nc) in enumerate(rows_data):
        yc = h_tot - (i + 0.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, lbls[i]))
        slot = 0
        for _ in range(na):
            xc = w_lbl + 0.36 + slot * 0.42
            lines.append('\\fill[black] (%.2f,%.2f) circle (0.13);' % (xc, yc))
            slot += 1
        for _ in range(nb):
            xc = w_lbl + 0.36 + slot * 0.42
            lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;' % (xc, yc + 0.13, xc - 0.13, yc - 0.11, xc + 0.13, yc - 0.11))
            slot += 1
        for _ in range(nc):
            xc = w_lbl + 0.36 + slot * 0.42
            lines.append('\\draw[line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - 0.12, yc - 0.12, xc + 0.12, yc + 0.12))
            slot += 1
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    pic = '\n'.join(lines)
    ta = sum(r[0] for r in rows_data)
    tb = sum(r[1] for r in rows_data)
    tc = sum(r[2] for r in rows_data)
    tall = ta + tb + tc
    row_sums = [sum(r) for r in rows_data]
    mx_r = row_sums.index(max(row_sums))
    noidungcauhoi = 'Biểu đồ tranh dưới đây ghi lại kết quả phân loại qua $4$ đợt thử nghiệm (mỗi kí hiệu ứng với $1$ lần: $\\bullet$ là loại $I$, $\\triangle$ là loại $II$, $\\square$ là loại $III$):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Tổng số lần thử nghiệm qua cả $4$ đợt bằng $%d$' % tall,
         'Đúng. Số kết quả từng đợt là $%d, %d, %d, %d$, tổng bằng $%d$.' % (row_sums[0], row_sums[1], row_sums[2], row_sums[3], tall)),
        ('Tổng số lần thử nghiệm qua cả $4$ đợt bằng $%d$' % (tall + 2),
         'Sai. Tổng số lần thử nghiệm đúng là $%d$.' % tall),
    )
    p2 = (
        ('\\True Kết quả loại $I$ ($\\bullet$) xuất hiện tất cả $%d$ lần và loại $II$ ($\\triangle$) xuất hiện $%d$ lần' % (ta, tb),
         'Đúng. Đếm trực tiếp qua $4$ hàng có $%d$ kí hiệu $\\bullet$ và $%d$ kí hiệu $\\triangle$.' % (ta, tb)),
        ('Kết quả loại $III$ ($\\square$) xuất hiện tất cả $%d$ lần' % (tc + 2),
         'Sai. Số kí hiệu $\\square$ qua $4$ đợt là $%d$.' % tc),
    )
    if tb > tc:
        p3 = (
            ('\\True Kết quả loại $I$ xuất hiện nhiều hơn kết quả loại $III$ đúng $%d$ lần' % (ta - tc),
             'Đúng. Hiệu số giữa loại $I$ và loại $III$ là $%d - %d = %d$.' % (ta, tc, ta - tc)),
            ('Số lần xuất hiện của loại $III$ lớn hơn số lần xuất hiện của loại $II$',
             'Sai. Loại $II$ có $%d$ lần, nhiều hơn loại $III$ ($%d$ lần).' % (tb, tc)),
        )
    else:
        p3 = (
            ('\\True Kết quả loại $I$ xuất hiện nhiều hơn kết quả loại $III$ đúng $%d$ lần' % (ta - tc),
             'Đúng. Hiệu số giữa loại $I$ và loại $III$ là $%d - %d = %d$.' % (ta, tc, ta - tc)),
            ('Kết quả loại $I$ xuất hiện ít hơn kết quả loại $III$',
             'Sai. Loại $I$ có $%d$ lần, nhiều hơn loại $III$ ($%d$ lần).' % (ta, tc)),
        )
    p4 = (
        ('\\True Đợt có nhiều kết quả nhất đạt $%d$ lần thử (là %s)' % (row_sums[mx_r], lbls[mx_r]),
         'Đúng. Số lượt từng đợt là $%d, %d, %d, %d$, cao nhất là $%d$ tại %s.' % (row_sums[0], row_sums[1], row_sums[2], row_sums[3], row_sums[mx_r], lbls[mx_r])),
        ('Cả $4$ đợt đều có số lượng kí hiệu mỗi loại bằng nhau',
         'Sai. Ở các đợt có sự chênh lệch giữa số lượng các kí hiệu.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
