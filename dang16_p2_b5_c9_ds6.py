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

def bt_dang16_p2_b5_c9_ds6(self):
    # 12 sectors, crisp labels using short strings so zero overlap on 12-sector wheel
    secs_raw = ['$100$', '$200$', '$500$', 'Mất', '$300$', '$100$', 'Thêm', '$200$', '$400$', 'Mất', '$600$', '$300$']
    arr_i = random.choice([0, 2, 3, 4, 6, 8, 10])
    hit = secs_raw[arr_i]
    pic = _tikz_spinner(secs_raw, arrow_idx=arr_i, r_outer=1.95, lbl_ratio=0.72)
    noidungcauhoi = 'Một trò chơi quay chiếc nón chia $12$ ô bằng nhau ghi các mức điểm (đơn vị: điểm) và hai ô đặc biệt là ``Mất\'\' (mất lượt), ``Thêm\'\' (thêm lượt) như hình vẽ (hình dưới minh họa một lần quay kim dừng tại ô %s):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % (hit, pic)
    p1 = (
        ('\\True Tập hợp các kết quả có thể xảy ra khi quay chiếc nón gồm $8$ kết quả phân biệt: $100; 200; 300; 400; 500; 600$; Mất; Thêm',
         'Đúng. Dù có $12$ ô nhưng $100; 200; 300$ và ``Mất\'\' lặp lại nên chỉ có $8$ kết quả phân biệt.'),
        ('Có đúng $12$ mức điểm số đôi một khác nhau trên chiếc nón',
         'Sai. Trên nón có $2$ ô ``Mất\'\' và một số mức điểm lặp lại như $100; 200; 300$.'),
    )
    p2 = (
        ('\\True Có $4$ giá trị mức điểm có thể quay trúng thỏa mãn điều kiện ``từ $300$ điểm trở lên\'\' là $300; 400; 500; 600$',
         'Đúng. Các mức điểm từ $300$ trở lên trên nón gồm $300; 400; 500; 600$.'),
        ('Trên chiếc nón có thể quay trúng ô ghi $1000$ điểm',
         'Sai. Mức điểm cao nhất trên nón là $600$ điểm.'),
    )
    is_num = hit.startswith('$')
    p3 = (
        ('\\True Ở lượt quay minh họa trên hình, sự kiện ``Người chơi quay vào ô ghi số điểm\'\' %s' % ('xảy ra' if is_num else 'không xảy ra'),
         'Đúng. Mũi tên dừng tại ô %s.' % hit),
        ('Ở lượt quay minh họa trên hình, sự kiện ``Người chơi quay vào ô ghi số điểm\'\' %s' % ('không xảy ra' if is_num else 'xảy ra'),
         'Sai. Mũi tên đang dừng tại ô %s.' % hit),
    )
    p4 = (
        ('\\True Sự kiện ``Người chơi không quay vào ô Mất\'\' xảy ra với $7$ kết quả có thể phân biệt trên nón',
         'Đúng. Loại trừ kết quả ``Mất\'\', còn lại $7$ kết quả phân biệt là $100; 200; 300; 400; 500; 600$; Thêm.'),
        ('Người chơi luôn có thể đoán chắc chắn trước kết quả của mỗi lần quay chiếc nón',
         'Sai. Kết quả quay là ngẫu nhiên, không đoán chắc trước được.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
