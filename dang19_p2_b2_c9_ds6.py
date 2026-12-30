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


def bt_dang19_p2_b2_c9_ds6(self):
    days = ['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm']
    # (hai long ●, binh thuong △, khong hai long □)
    rows_data = [(random.randint(3, 5), random.randint(1, 3), random.randint(0, 2)) for _ in range(4)]
    h_row = 0.62
    h_tot = 4 * h_row
    w_lbl = 1.9
    max_len = max(sum(r) for r in rows_data)
    w_tot = w_lbl + max_len * 0.42 + 0.35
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
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, days[i]))
        slot = 0
        for _ in range(na):
            xc = w_lbl + 0.34 + slot * 0.40
            lines.append('\\fill[black] (%.2f,%.2f) circle (0.12);' % (xc, yc))
            slot += 1
        for _ in range(nb):
            xc = w_lbl + 0.34 + slot * 0.40
            lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;' % (xc, yc + 0.12, xc - 0.12, yc - 0.10, xc + 0.12, yc - 0.10))
            slot += 1
        for _ in range(nc):
            xc = w_lbl + 0.34 + slot * 0.40
            lines.append('\\draw[line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - 0.11, yc - 0.11, xc + 0.11, yc + 0.11))
            slot += 1
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    pic = '\n'.join(lines)
    t_hl = sum(r[0] for r in rows_data)
    t_bt = sum(r[1] for r in rows_data)
    t_khl = sum(r[2] for r in rows_data)
    t_all = t_hl + t_bt + t_khl
    noidungcauhoi = 'Một bộ phận tiếp dân ghi nhận kết quả đánh giá của người dân từ Thứ Hai đến Thứ Năm qua biểu đồ tranh sau (mỗi biểu tượng ứng với $1$ lượt đánh giá: $\\bullet$ Hài lòng, $\\triangle$ Bình thường, $\\square$ Không hài lòng):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Trong $4$ ngày đó, có tổng cộng $%d$ lượt người dân tham gia đánh giá' % t_all,
         'Đúng. Tổng số lượt là $(%d + %d + %d) = %d$ lượt.' % (t_hl, t_bt, t_khl, t_all)),
        ('Trong $4$ ngày đó, có tổng cộng $%d$ lượt người dân tham gia đánh giá' % (t_all - 2),
         'Sai. Tổng số lượt đánh giá bằng $%d$.' % t_all),
    )
    p2 = (
        ('\\True Có $%d$ lượt đánh giá ``Hài lòng\'\' và $%d$ lượt đánh giá ``Bình thường\'\'' % (t_hl, t_bt),
         'Đúng. Đếm số $\\bullet$ có $%d$ lượt và số $\\triangle$ có $%d$ lượt.' % (t_hl, t_bt)),
        ('Số lượt đánh giá ``Không hài lòng\'\' là $%d$ lượt' % (t_khl + 3),
         'Sai. Số kí hiệu $\\square$ (Không hài lòng) qua $4$ ngày chỉ có $%d$ lượt.' % t_khl),
    )
    p3 = (
        ('\\True Lượt đánh giá ``Hài lòng\'\' chiếm đa số (nhiều hơn tổng số lượt ``Bình thường\'\' và ``Không hài lòng\'\')' if t_hl > t_bt + t_khl else '\\True Tổng số lượt ``Bình thường\'\' và ``Không hài lòng\'\' là $%d$ lượt' % (t_bt + t_khl),
         'Đúng. Có $%d$ lượt Hài lòng, so với tổng $%d + %d = %d$ lượt còn lại.' % (t_hl, t_bt, t_khl, t_bt + t_khl)),
        ('Số lượt ``Không hài lòng\'\' nhiều hơn số lượt ``Hài lòng\'\'',
         'Sai. Số lượt Không hài lòng là $%d$, ít hơn rất nhiều so với $%d$ lượt Hài lòng.' % (t_khl, t_hl)),
    )
    d_sums = [sum(r) for r in rows_data]
    mx_d = days[d_sums.index(max(d_sums))]
    p4 = (
        ('\\True Tổng số lượt đánh giá trong ngày %s đạt $%d$ lượt (cao nhất trong $4$ ngày)' % (mx_d, max(d_sums)),
         'Đúng. Số lượt từng ngày là: Thứ Hai ($%d$), Thứ Ba ($%d$), Thứ Tư ($%d$), Thứ Năm ($%d$).' % (d_sums[0], d_sums[1], d_sums[2], d_sums[3])),
        ('Cả $4$ ngày đều có số lượt đánh giá ``Hài lòng\'\' dưới $3$ lượt',
         'Sai. Mỗi ngày đều có từ $3$ lượt Hài lòng trở lên.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
