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

def bt_dang4_p2_b5_c9_ds6(self):
    secs_raw = ['X', 'X', 'X', 'Y', 'Y', 'Z', 'Z', 'Z']
    random.shuffle(secs_raw)
    arr_i = random.randint(0, 7)
    hit = secs_raw[arr_i]
    secs = ['$%s$' % c for c in secs_raw]
    pic = _tikz_spinner(secs, arrow_idx=arr_i)
    noidungcauhoi = 'Quay tấm bìa chia $8$ hình quạt bằng nhau ghi ba loại kí hiệu $X, Y, Z$ như hình vẽ (mũi tên đang chỉ vào ô $%s$):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % (hit, pic)
    p1 = (
        ('\\True Thí nghiệm trên có đúng $3$ kết quả có thể về kí hiệu là $X, Y, Z$',
         'Đúng. Dù có $8$ ô nhưng chỉ dùng $3$ kí hiệu khác nhau là $X, Y, Z$.'),
        ('Thí nghiệm trên có $8$ kết quả có thể khác nhau về mặt kí hiệu',
         'Sai. Chỉ có $3$ kí hiệu phân biệt là $X, Y, Z$.'),
    )
    p2 = (
        ('\\True Tập hợp các kết quả để sự kiện ``Mũi tên không chỉ vào ô $X$\'\' xảy ra là $\\{Y; Z\\}$',
         'Đúng. Loại bỏ $X$ khỏi $\\{X; Y; Z\\}$ còn lại $Y$ và $Z$.'),
        ('Sự kiện ``Mũi tên không chỉ vào ô $X$\'\' chỉ có duy nhất $1$ kết quả có thể là $Y$',
         'Sai. Còn kết quả $Z$ nữa, nên gồm $Y$ và $Z$.'),
    )
    p3 = (
        ('\\True Ở lần quay trên, sự kiện ``Mũi tên chỉ vào ô $%s$ hoặc $Z$\'\' xảy ra' % ('X' if hit != 'Z' else 'Y'),
         'Đúng. Vì mũi tên chỉ vào ô $%s$ nên điều kiện ``$%s$ hoặc $Z$\'\' được thỏa mãn.' % (hit, 'X' if hit != 'Z' else 'Y')),
        ('Ở lần quay trên, sự kiện ``Mũi tên chỉ vào ô $W$\'\' xảy ra',
         'Sai. Trên tấm bìa không có ô $W$ và mũi tên đang chỉ vào ô $%s$.' % hit),
    )
    other_hit = [c for c in ['X', 'Y', 'Z'] if c != hit]
    p4 = (
        ('\\True Ở lần quay trên, sự kiện ``Mũi tên chỉ vào ô $%s$\'\' không xảy ra' % other_hit[0],
         'Đúng. Mũi tên dừng ở ô $%s$ nên không chỉ vào ô $%s$.' % (hit, other_hit[0])),
        ('Trước khi quay, ta biết chắc chắn mũi tên sẽ chỉ vào ô $X$ vì có tới $3$ ô ghi chữ $X$',
         'Sai. Không thể đoán chắc chắn kết quả trước khi quay.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
