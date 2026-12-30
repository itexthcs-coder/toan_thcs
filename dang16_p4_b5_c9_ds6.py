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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def _tikz_spinner(sectors, arrow_idx=None, r_outer=1.68, lbl_ratio=0.69):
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

def bt_dang16_p4_b5_c9_ds6(self):
    pts = random.choice([
        ['100', '200', '300', '500'],
        ['100', '200', '400', '600'],
        ['50', '100', '200', '500'],
    ])
    pts_int = [int(x) for x in pts]
    specials = ['Mất lượt', 'Nhân đôi', 'May mắn']
    secs = pts + ['Mất lượt', 'Nhân đôi', 'May mắn'] + [random.choice(pts[:3]) for _ in range(5)]
    random.shuffle(secs)
    arr_idx = random.randint(0, 11)
    hit = secs[arr_idx]
    distinct_lbls = sorted(set(secs), key=lambda s: (0 if s.isdigit() else 1, int(s) if s.isdigit() else 0, s))
    sums = sorted({u + v for u in pts_int for v in pts_int})
    is_pts = hit in pts
    lbl_map = {'Mất lượt': 'Mất\\\\lượt', 'Nhân đôi': 'Nhân\\\\đôi', 'May mắn': 'May\\\\mắn'}
    secs_tikz = [lbl_map[s] if s in lbl_map else ('$%s$' % s) for s in secs]
    noidungcauhoi = (
        'Trong ngày hội Toán học của trường, một gian hàng dùng “Chiếc nón kì diệu” chia thành $12$ hình quạt bằng nhau ghi các mức điểm thưởng và các ô đặc biệt như hình vẽ:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê tập hợp các kết quả có thể phân biệt khi quay chiếc nón một lần và cho biết có bao nhiêu kết quả như vậy.\n'
        '\\item Với vị trí mũi tên minh họa trên hình vẽ, trong hai sự kiện “Quay trúng ô ghi số điểm” và “Quay trúng ô đặc biệt không ghi điểm số”, sự kiện nào xảy ra?\n'
        '\\item Một bạn học sinh được quay $2$ lần độc lập và may mắn cả $2$ lần đều rơi vào các ô ghi số điểm ($%s$). Liệt kê tất cả các mức tổng số điểm khác nhau mà bạn đó có thể nhận được.\n'
        '\\end{enumEX}'
    ) % (_tikz_spinner(secs_tikz, arrow_idx=arr_idx, r_outer=2.12, lbl_ratio=0.70).replace('{\\scriptsize ', '{\\scriptsize\\shortstack{').replace('};', '}};'), '; '.join(pts))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các giá trị phân biệt xuất hiện trên chiếc nón gồm: %s.\\\\\n'
        'Vậy thí nghiệm có $%d$ kết quả có thể phân biệt.\n'
        '\\item Trên hình vẽ, mũi tên dừng ở ô “%s”, nên sự kiện “%s” xảy ra.\n'
        '\\item Cộng hai số bất kì thuộc tập $\\{%s\\}$ (có thể lặp lại hai lần quay cùng mức điểm), ta thu được các mức tổng điểm khác nhau gồm:\\\\\n%s (có $%d$ mức tổng điểm).\n'
        '\\end{enumEX}'
    ) % (
        '; '.join(distinct_lbls), len(distinct_lbls),
        hit, 'Quay trúng ô ghi số điểm' if is_pts else 'Quay trúng ô đặc biệt không ghi điểm số',
        '; '.join(pts),
        '; '.join(str(s) for s in sums), len(sums)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
