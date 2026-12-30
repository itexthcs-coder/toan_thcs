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



def _tikz_tally_table(rows, w_lbl=2.2):
    n_rows = len(rows)
    max_boxes = max((c + 4) // 5 for _, c in rows)
    w_tot = w_lbl + max(2, max_boxes) * 0.50 + 0.30
    h_row = 0.62
    h_tot = n_rows * h_row
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
    ]
    for r in range(1, n_rows):
        lines.append('\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (r * h_row, w_tot, r * h_row))
    for i, (lbl, cnt) in enumerate(rows):
        yc = h_tot - (i + 0.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, lbl))
        full_b = cnt // 5
        rem = cnt % 5
        n_boxes = full_b + (1 if rem > 0 else 0)
        for b in range(n_boxes):
            x0 = w_lbl + 0.22 + b * 0.48
            y0 = yc - 0.16
            s = 0.32
            k_strokes = 5 if b < full_b else rem
            if k_strokes >= 1:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0, x0, y0 + s))
            if k_strokes >= 2:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0 + s, x0 + s, y0 + s))
            if k_strokes >= 3:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0 + s, y0 + s, x0 + s, y0))
            if k_strokes >= 4:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0 + s, y0, x0, y0))
            if k_strokes >= 5:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0 + s, x0 + s, y0))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang20_p2_b3_c9_ds6(self):
    cnts = random.sample([8, 9, 10, 12, 13, 14, 15, 16], 3)
    lbls = ['Hành động', 'Hoạt hình', 'Hài']
    rows = [(lbls[i], cnts[i]) for i in range(3)]
    pic = _tikz_tally_table(rows, w_lbl=2.3)
    tot = sum(cnts)
    mx, mn = max(cnts), min(cnts)
    mx_l, mn_l = lbls[cnts.index(mx)], lbls[cnts.index(mn)]
    noidungcauhoi = 'Lớp 6A khảo sát sở thích xem ba thể loại phim và ghi lại bằng bảng kiểm đếm dưới đây (mỗi nét gạch tạo cạnh ô vuông hoặc đường chéo ứng với $1$ học sinh):\\\\\n%s\nKhi lập bảng thống kê và vẽ biểu đồ cột, xét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Số học sinh thích phim %s là $%d$ bạn và phim %s là $%d$ bạn' % (lbls[0], cnts[0], lbls[1], cnts[1]),
         'Đúng. Đếm các ô vuông $5$ gạch và nét gạch lẻ: %s có $%d$ bạn, %s có $%d$ bạn, %s có $%d$ bạn.' % (lbls[0], cnts[0], lbls[1], cnts[1], lbls[2], cnts[2])),
        ('Số học sinh thích phim %s là $%d$ bạn' % (lbls[0], cnts[0] + 2),
         'Sai. Phim %s có đúng $%d$ học sinh chọn.' % (lbls[0], cnts[0])),
    )
    p2 = (
        ('\\True Tổng số lượt bình chọn trong lớp là $%d$ học sinh' % tot,
         'Đúng. Tổng số bạn là $%d + %d + %d = %d$.' % (cnts[0], cnts[1], cnts[2], tot)),
        ('Tổng số lượt bình chọn trong lớp là $%d$ học sinh' % (tot - 3),
         'Sai. Tổng đúng là $%d$ học sinh.' % tot),
    )
    p3 = (
        ('\\True Trên biểu đồ cột, thể loại %s có cột cao nhất ($%d$ bạn) và %s có cột thấp nhất ($%d$ bạn)' % (mx_l, mx, mn_l, mn),
         'Đúng. Thể loại được yêu thích nhất là %s (%d bạn) và ít nhất là %s (%d bạn).' % (mx_l, mx, mn_l, mn)),
        ('Trên biểu đồ cột, thể loại %s có cột cao nhất' % mn_l,
         'Sai. Thể loại %s có cột thấp nhất ($%d$ bạn).' % (mn_l, mn)),
    )
    pct_mx = _fmt_dec((Decimal(mx * 100) / Decimal(tot)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    p4 = (
        ('\\True Thể loại %s chiếm $%s\\%%$ tổng số lượt bình chọn (làm tròn đến hàng phần mười)' % (mx_l, pct_mx),
         'Đúng. Tỉ lệ phần trăm là $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.' % (mx, tot, pct_mx)),
        ('Chênh lệch giữa thể loại nhiều nhất và ít nhất bằng $%d$ học sinh' % (mx - mn + 2),
         'Sai. Chênh lệch đúng bằng $%d - %d = %d$ học sinh.' % (mx, mn, mx - mn)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
