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

def _tikz_spinner(sectors, arrow_idx=None, r_outer=1.70, lbl_ratio=0.68):
    n = len(sectors)
    step = 360.0 / float(n)
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0) circle (%.2f);' % r_outer,
    ]
    for i, lbl in enumerate(sectors):
        ang = 90.0 - i * step
        ang_mid = 90.0 - (i + 0.5) * step
        rad_a = math.radians(ang)
        rad_m = math.radians(ang_mid)
        x1, y1 = 0.16 * math.cos(rad_a), 0.16 * math.sin(rad_a)
        x2, y2 = r_outer * math.cos(rad_a), r_outer * math.sin(rad_a)
        lines.append('\\draw[line width=0.8pt] (%.3f,%.3f)--(%.3f,%.3f);' % (x1, y1, x2, y2))
        xt, yt = lbl_ratio * r_outer * math.cos(rad_m), lbl_ratio * r_outer * math.sin(rad_m)
        lines.append('\\node at (%.3f,%.3f) {\\scriptsize %s};' % (xt, yt, lbl))
    lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (0,0) circle (0.16);')
    if arrow_idx is not None:
        ang_arr = 90.0 - (arrow_idx + 0.5) * step
        rad_arr = math.radians(ang_arr)
        ax1, ay1 = (r_outer + 0.55) * math.cos(rad_arr), (r_outer + 0.55) * math.sin(rad_arr)
        ax2, ay2 = (r_outer + 0.05) * math.cos(rad_arr), (r_outer + 0.05) * math.sin(rad_arr)
        lines.append('\\draw[->, line width=1.6pt] (%.3f,%.3f)--(%.3f,%.3f);' % (ax1, ay1, ax2, ay2))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang3_p2_b5_c9_ds6(self):
    # 8 sectors with values from [1, 2, 3, 4, 5, 6, 7], e.g. 4 appears twice
    vals8 = [1, 2, 3, 4, 4, 5, 6, 7]
    random.shuffle(vals8)
    arr_i = random.randint(0, 7)
    val = vals8[arr_i]
    secs = ['$%d$' % k for k in vals8]
    pic = _tikz_spinner(secs, arrow_idx=arr_i)
    noidungcauhoi = 'Quay tấm bìa chia $8$ hình quạt bằng nhau ghi các số như hình vẽ và thấy mũi tên dừng ở ô ghi số $%d$:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % (val, pic)
    p1 = (
        ('\\True Tập hợp tất cả các kết quả có thể của thí nghiệm quay tấm bìa là $\\{1; 2; 3; 4; 5; 6; 7\\}$',
         'Đúng. Các số phân biệt ghi trên $8$ ô là $1; 2; 3; 4; 5; 6; 7$ ($7$ kết quả có thể).'),
        ('Tập hợp tất cả các kết quả có thể của thí nghiệm quay tấm bìa gồm $8$ giá trị số đôi một khác nhau',
         'Sai. Số $4$ lặp lại ở $2$ ô nên chỉ có $7$ giá trị số phân biệt.'),
    )
    other = random.choice([z for z in [1, 2, 3, 4, 5, 6, 7] if z != val])
    p2 = (
        ('\\True Với lần quay trên, sự kiện ``Mũi tên chỉ vào ô ghi số $%d$ hoặc $%d$\'\' xảy ra' % (min(val, other), max(val, other)),
         'Đúng. Vì mũi tên chỉ vào ô số $%d$ nên sự kiện trên xảy ra.' % val),
        ('Với lần quay trên, sự kiện ``Mũi tên chỉ vào ô ghi số $%d$\'\' xảy ra' % other,
         'Sai. Mũi tên đang chỉ vào ô số $%d$, không phải số $%d$.' % (val, other)),
    )
    gt4 = val > 4
    p3 = (
        ('\\True Với lần quay trên, sự kiện ``Mũi tên chỉ vào ô ghi số lớn hơn $4$\'\' %s' % ('xảy ra' if gt4 else 'không xảy ra'),
         'Đúng. Vì $%d %s 4$.' % (val, '>' if gt4 else '\\le')),
        ('Với lần quay trên, sự kiện ``Mũi tên chỉ vào ô ghi số lớn hơn $4$\'\' %s' % ('không xảy ra' if gt4 else 'xảy ra'),
         'Sai. Vì $%d %s 4$.' % (val, '>' if gt4 else '\\le')),
    )
    p4 = (
        ('\\True Tập hợp các kết quả để sự kiện ``Mũi tên chỉ vào ô ghi số chia hết cho $3$\'\' xảy ra là $\\{3; 6\\}$',
         'Đúng. Trong $\\{1; 2; 3; 4; 5; 6; 7\\}$, chỉ có $3$ và $6$ chia hết cho $3$.'),
        ('Sự kiện ``Mũi tên chỉ vào ô ghi số chẵn\'\' chỉ có $2$ kết quả giá trị có thể là $2$ và $4$',
         'Sai. Còn số $6$ nữa, nên tập các giá trị chẵn có thể là $\\{2; 4; 6\\}$.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
