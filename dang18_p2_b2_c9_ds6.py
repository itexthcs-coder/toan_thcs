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


def bt_dang18_p2_b2_c9_ds6(self):
    k = random.choice([4, 6, 10])
    half_idx = random.randint(0, 3)
    fulls = random.sample(range(1, 5), 4)
    halves = [i == half_idx for i in range(4)]
    foods = ['Phở', 'Bánh mì', 'Bún', 'Xôi']
    rows = [(foods[i], fulls[i], halves[i]) for i in range(4)]
    pic = _tikz_picto(rows, icon='circle', note='(Mỗi hình tròn nguyên ứng với $%d$ học sinh)' % k, w_lbl=2.1)
    vals = [fulls[i] * k + (k // 2 if halves[i] else 0) for i in range(4)]
    tot = sum(vals)
    mx = max(vals)
    mx_food = foods[vals.index(mx)]
    noidungcauhoi = 'Biểu đồ tranh dưới đây cho biết món ăn sáng yêu thích của các học sinh trong một lớp (nửa hình tròn ứng với nửa số học sinh của một hình tròn nguyên):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Có $%d$ học sinh thích món %s' % (vals[half_idx], foods[half_idx]),
         'Đúng. Hàng %s có $%d$ hình tròn nguyên và $1$ nửa hình tròn, ứng với $%d \\cdot %d + %d = %d$ học sinh.' % (foods[half_idx], fulls[half_idx], fulls[half_idx], k, k // 2, vals[half_idx])),
        ('Có $%d$ học sinh thích món %s' % (fulls[half_idx] * k, foods[half_idx]),
         'Sai. Hàng %s còn có $1$ nửa hình tròn ứng với $%d$ học sinh nên tổng cộng là $%d$ bạn.' % (foods[half_idx], k // 2, vals[half_idx])),
    )
    mn = min(vals)
    mn_food = foods[vals.index(mn)]
    p2 = (
        ('\\True Món ăn sáng được nhiều học sinh yêu thích nhất là %s với $%d$ bạn' % (mx_food, mx),
         'Đúng. Số bạn chọn từng món là: Phở ($%d$), Bánh mì ($%d$), Bún ($%d$), Xôi ($%d$), nên %s nhiều nhất.' % (vals[0], vals[1], vals[2], vals[3], mx_food)),
        ('Món ăn sáng được nhiều học sinh yêu thích nhất là %s' % mn_food,
         'Sai. Món %s có ít bạn chọn nhất ($%d$ bạn), còn nhiều nhất là %s ($%d$ bạn).' % (mn_food, mn, mx_food, mx)),
    )
    p3 = (
        ('\\True Cả lớp có tất cả $%d$ học sinh tham gia khảo sát' % tot,
         'Đúng. Tổng số học sinh là $%d + %d + %d + %d = %d$.' % (vals[0], vals[1], vals[2], vals[3], tot)),
        ('Độ chênh lệch số học sinh chọn Phở và Xôi là $%d$ bạn' % (abs(vals[0] - vals[3]) + 2),
         'Sai. Chênh lệch giữa hai món là $|%d - %d| = %d$ bạn.' % (vals[0], vals[3], abs(vals[0] - vals[3]))),
    )
    p4 = (
        ('\\True Tổng số học sinh chọn hai món Bún và Xôi là $%d$ bạn' % (vals[2] + vals[3]),
         'Đúng. Số học sinh chọn Bún là $%d$, chọn Xôi là $%d$, tổng là $%d$ bạn.' % (vals[2], vals[3], vals[2] + vals[3])),
        ('Nếu chuyển sang bảng thống kê thì hàng món %s ghi số thập phân $%s$' % (foods[half_idx], _fmt_dec(Decimal(fulls[half_idx]) + Decimal('0.5'))),
         'Sai. Bảng thống kê ghi số học sinh thực tế là $%d$ (số tự nhiên), không ghi số hình biểu tượng.' % vals[half_idx]),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
