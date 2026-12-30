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



def _tikz_negbar(labels, values, ticks, x_title='', y_title='', step_x=1.22):
    n = len(labels)
    y_min = min(ticks)
    y_max = max(ticks)
    h_plot = 3.2
    sy = h_plot / float(y_max - y_min)
    y0 = -y_min * sy
    col_w = 0.52
    x_end = 0.8 + (n - 1) * step_x + 0.85
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    for t in ticks:
        yt = y0 + t * sy
        if t != 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, t))
    lines.append('\\draw[->, line width=1pt] (0,%.2f)--(%.2f,%.2f) node[right] {%s};' % (y0, x_end, y0, x_title))
    lines.append('\\draw[->, line width=1pt] (0,-0.12)--(0,%.2f) node[above] {%s};' % (h_plot + 0.45, y_title))
    for i, (lbl, v) in enumerate(zip(labels, values)):
        xc = 0.8 + i * step_x
        yv = y0 + v * sy
        if v >= 0:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, y0, xc + col_w / 2.0, yv))
            lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, yv + 0.04, v))
        else:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, yv, xc + col_w / 2.0, y0))
            lines.append('\\node[below, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, yv - 0.04, v))
        lines.append('\\node[below] at (%.2f,-0.48) {%s};' % (xc, lbl))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang18_p2_b3_c9_ds6(self):
    t1 = random.choice([-10, -9, -8])
    t2 = random.choice([-6, -5, -4])
    t3 = random.choice([5, 6, 8, 9])
    vals = [t1, t2, t3]
    lbls = ['Tháng 1', 'Tháng 2', 'Tháng 3']
    ticks = [-10, -5, 0, 5, 10]
    pic = _tikz_negbar(lbls, vals, ticks, x_title='Tháng', y_title='Lợi nhuận (triệu đồng)', step_x=1.45)
    tot = t1 + t2 + t3
    noidungcauhoi = 'Biểu đồ cột dưới đây cho biết lợi nhuận của một cửa hàng trong quý I (đơn vị: triệu đồng; cột nằm dưới trục ngang thể hiện số tiền bị lỗ):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Cửa hàng bị lỗ vào Tháng 1 ($%d$ triệu đồng) và Tháng 2 ($%d$ triệu đồng), có lãi vào Tháng 3 ($%d$ triệu đồng)' % (t1, t2, t3),
         'Đúng. Hai cột Tháng 1, Tháng 2 hướng xuống dưới mang giá trị âm (lỗ), cột Tháng 3 hướng lên trên mang giá trị dương (lãi).'),
        ('Tháng 1 và Tháng 2 cửa hàng thu được lãi dương',
         'Sai. Hai cột nằm dưới trục ngang thể hiện kết quả lỗ ($%d$ và $%d$ triệu đồng).' % (t1, t2)),
    )
    p2 = (
        ('\\True Tổng lợi nhuận của cửa hàng trong cả quý I là $%d$ triệu đồng' % tot,
         'Đúng. Tổng lợi nhuận là $(%d) + (%d) + %d = %d$ (triệu đồng).' % (t1, t2, t3, tot)),
        ('Tổng lợi nhuận của cửa hàng trong cả quý I là $%d$ triệu đồng' % (abs(t1) + abs(t2) + t3),
         'Sai. Lợi nhuận âm phải trừ đi khi cộng tổng: $(%d) + (%d) + %d = %d$ triệu đồng.' % (t1, t2, t3, tot)),
    )
    p3 = (
        ('\\True Chênh lệch lợi nhuận giữa Tháng 3 và Tháng 1 bằng $%d$ triệu đồng' % (t3 - t1),
         'Đúng. Chênh lệch là $%d - (%d) = %d$ (triệu đồng).' % (t3, t1, t3 - t1)),
        ('Cửa hàng bị lỗ nhiều nhất vào Tháng 2',
         'Sai. Tháng 1 lỗ $%d$ triệu, nhiều hơn Tháng 2 (lỗ $%d$ triệu).' % (abs(t1), abs(t2))),
    )
    p4 = (
        ('\\True Tính chung cả quý I, cửa hàng vẫn đang bị lỗ tổng cộng $%d$ triệu đồng' % abs(tot),
         'Đúng. Vì tổng lợi nhuận cả quý bằng $%d < 0$ nên chung quý I bị lỗ $%d$ triệu đồng.' % (tot, abs(tot))),
        ('Biểu đồ trên vẽ sai vì không được phép vẽ cột hướng xuống dưới trục ngang',
         'Sai. Vẽ cột hướng xuống dưới là cách biểu diễn chuẩn cho số liệu âm trên biểu đồ cột.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
