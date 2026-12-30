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


def bt_dang12_p2_b3_c9_ds6(self):
    base = random.choice([100, 200])
    vals = [base + 10, base + 20, base + 40, base + 30]
    lbls = ['$T_1$', '$T_2$', '$T_3$', '$T_4$']
    # Ve TikZ truc dung co khoang ngat tu 0 len base: 0 o y=0, base o y=0.6, base+10..base+40 o y=1.2..3.0
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    y_map = [(0, 0.0), (base, 0.6), (base + 10, 1.2), (base + 20, 1.8), (base + 30, 2.4), (base + 40, 3.0)]
    x_end = 4.8
    for val_t, yt in y_map:
        if val_t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, val_t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {Mốc};' % x_end)
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,3.45) node[above] {Giá trị};')
    for i, (lbl, v) in enumerate(zip(lbls, vals)):
        xc = 0.8 + i * 1.05
        # v = base + 10..40 => y = 0.6 + (v - base) * 0.06
        hv = 0.6 + (v - base) * 0.06
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - 0.26, xc + 0.26, hv))
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
        lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, hv + 0.04, v))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    pic = '\n'.join(lines)
    tot = sum(vals)
    noidungcauhoi = 'Quan sát biểu đồ cột dưới đây (lưu ý khoảng cách từ $0$ đến $%d$ được vẽ thu gọn so với các khoảng chia $10$ đơn vị phía trên):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % (base, pic)
    p1 = (
        ('\\True Khoảng cách hình học từ gốc $0$ đến vạch $%d$ trên trục đứng không tỉ lệ bằng $10$ lần khoảng cách $10$ đơn vị phía trên' % base,
         'Đúng. Đó là cách vẽ thu gọn khoảng gốc $0$ để làm nổi bật phần chênh lệch giữa các số liệu lớn gần nhau.'),
        ('Vì cột $T_3$ cao gấp đôi cột $T_1$ trên hình vẽ nên giá trị của $T_3$ ($%d$) cũng gấp đôi giá trị của $T_1$ ($%d$)' % (vals[2], vals[0]),
         'Sai. $%d$ không gấp đôi $%d$; chiều cao hình học bị ảnh hưởng bởi đoạn thu gọn từ $0$ đến $%d$.' % (vals[2], vals[0], base)),
    )
    p2 = (
        ('\\True Giá trị thực tế của $T_3$ lớn hơn $T_1$ đúng $30$ đơn vị',
         'Đúng. Hiệu số là $%d - %d = 30$.' % (vals[2], vals[0])),
        ('Giá trị thực tế của $T_3$ lớn hơn $T_1$ đúng $40$ đơn vị',
         'Sai. Hiệu số đúng là $%d - %d = 30$.' % (vals[2], vals[0])),
    )
    p3 = (
        ('\\True Tổng giá trị của cả bốn mốc $T_1, T_2, T_3, T_4$ bằng $%d$' % tot,
         'Đúng. Tổng cộng là $%d + %d + %d + %d = %d$.' % (vals[0], vals[1], vals[2], vals[3], tot)),
        ('Tổng giá trị của cả bốn mốc $T_1, T_2, T_3, T_4$ bằng $%d$' % (tot - 20),
         'Sai. Tổng đúng bằng $%d$.' % tot),
    )
    p4 = (
        ('\\True Các số liệu trên biểu đồ đều lớn hơn $%d$ và cột $T_4$ cao hơn cột $T_2$' % base,
         'Đúng. Giá trị nhỏ nhất là $%d > %d$, và $T_4 = %d > T_2 = %d$.' % (vals[0], base, vals[3], vals[1])),
        ('Cách vẽ thu gọn khoảng gốc $0$ như trên là hoàn toàn sai quy tắc biểu đồ cột',
         'Sai. Đây là kĩ thuật vẽ hợp lí khi các số liệu đều lớn và gần nhau.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
