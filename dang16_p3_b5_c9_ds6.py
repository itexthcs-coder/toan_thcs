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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def _tikz_spinner(sectors, arrow_idx=None, r_outer=1.65, lbl_ratio=0.68):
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
        ax1, ay1 = (r_outer + 0.52) * math.cos(rad_arr), (r_outer + 0.52) * math.sin(rad_arr)
        ax2, ay2 = (r_outer + 0.05) * math.cos(rad_arr), (r_outer + 0.05) * math.sin(rad_arr)
        lines.append('\\draw[->, line width=1.6pt] (%.3f,%.3f)--(%.3f,%.3f);' % (ax1, ay1, ax2, ay2))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang16_p3_b5_c9_ds6(self):
    while True:
        prizes = random.choice([
            [10, 20, 50, 100, 150],
            [10, 30, 50, 80, 100],
            [20, 40, 50, 100, 200],
            [10, 20, 40, 80, 120],
        ])
        secs = [0, 0] + prizes + [random.choice(prizes[:4]) for _ in range(5)]
        random.shuffle(secs)
        vals = sorted(set(secs))
        sums = sorted({u + v for u in vals for v in vals})
        T = random.choice([50, 80, 100, 120])
        qual = [s for s in sums if s >= T]
        ans = len(qual)
        if 4 <= ans <= 20:
            break
    secs_str = ['Mất' if v == 0 else '$%d$' % v for v in secs]
    pic = _tikz_spinner(secs_str, arrow_idx=None, r_outer=1.78, lbl_ratio=0.73)
    nz_vals = [v for v in vals if v > 0]
    noidungcauhoi = (
        'Một siêu thị tổ chức chương trình “Vòng quay may mắn” với tấm bìa hình tròn chia thành $12$ hình quạt bằng nhau ghi số tiền thưởng (đơn vị: nghìn đồng) hoặc ô “Mất” ($0$ nghìn đồng) như hình vẽ:\\\\\n%s\n'
        'Mỗi khách hàng được quay $2$ lần độc lập và nhận tổng số tiền thưởng của cả $2$ lần quay. '
        'Hỏi có bao nhiêu mức tổng số tiền thưởng khác nhau (đơn vị: nghìn đồng) lớn hơn hoặc bằng $%d$ nghìn đồng mà khách hàng có thể nhận được?'
    ) % (pic, T)
    loigiai = (
        'Các mức tiền nhận được trong mỗi lần quay gồm $0$ (ô Mất) và $%s$ (nghìn đồng).\\\\\n'
        'Tổng số tiền sau $2$ lần quay đạt giá trị từ $%d$ nghìn đồng trở lên gồm: %s (nghìn đồng).\\\\\n'
        'Đếm được tất cả $%d$ mức tổng tiền thưởng khác nhau.'
    ) % ('; '.join(str(v) for v in nz_vals), T, '; '.join(str(s) for s in qual), ans)
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
