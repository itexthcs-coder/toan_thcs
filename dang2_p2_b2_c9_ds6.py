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


def bt_dang2_p2_b2_c9_ds6(self):
    base = random.choice([10, 20, 30])
    vals = [base + 1, base + 3, base + 5, base + 7]
    # tong tan so = 20 de % chia het cho 5
    freqs = random.choice([(4, 6, 5, 5), (3, 7, 6, 4), (5, 4, 7, 4), (2, 8, 6, 4)])
    raw = []
    for v, f in zip(vals, freqs):
        raw.extend([v] * f)
    random.shuffle(raw)
    raw_txt = '; '.join('$%d$' % v for v in raw)
    mx_f = max(freqs)
    mx_v = vals[freqs.index(mx_f)]
    ge_cnt = freqs[2] + freqs[3]
    pct_ge = ge_cnt * 100 // 20
    tot_sum = sum(v * f for v, f in zip(vals, freqs))
    noidungcauhoi = 'Cho dãy số liệu gồm $20$ số tự nhiên sau đây:\\\\\n%s.\\\\\nKhi lập bảng thống kê tần số cho bốn giá trị $%d, %d, %d, %d$, xét các khẳng định sau:' % (raw_txt, vals[0], vals[1], vals[2], vals[3])
    p1 = (
        ('\\True Giá trị có tần số lớn nhất trong dãy là $%d$ (xuất hiện $%d$ lần)' % (mx_v, mx_f),
         'Đúng. Tần số tương ứng của $%d, %d, %d, %d$ là $%d, %d, %d, %d$, nên $%d$ xuất hiện nhiều nhất ($%d$ lần).' % (vals[0], vals[1], vals[2], vals[3], freqs[0], freqs[1], freqs[2], freqs[3], mx_v, mx_f)),
        ('Giá trị $%d$ xuất hiện ít nhất trong dãy trên' % mx_v,
         'Sai. Giá trị $%d$ có tần số lớn nhất ($%d$ lần).' % (mx_v, mx_f)),
    )
    p2 = (
        ('\\True Có $%d$ số trong dãy lớn hơn hoặc bằng $%d$' % (ge_cnt, vals[2]),
         'Đúng. Các số $\\ge %d$ gồm $%d$ (có $%d$ lần) và $%d$ (có $%d$ lần), tổng cộng $%d$ số.' % (vals[2], vals[2], freqs[2], vals[3], freqs[3], ge_cnt)),
        ('Có $%d$ số trong dãy lớn hơn hoặc bằng $%d$' % (ge_cnt + 2, vals[2]),
         'Sai. Số lượng các số $\\ge %d$ là $%d + %d = %d$.' % (vals[2], freqs[2], freqs[3], ge_cnt)),
    )
    p3 = (
        ('\\True Nhóm các số lớn hơn hoặc bằng $%d$ chiếm $%d\\%%$ tổng số lượng phần tử của dãy' % (vals[2], pct_ge),
         'Đúng. Tỉ lệ phần trăm là $\\dfrac{%d}{20} \\cdot 100\\%% = %d\\%%$.' % (ge_cnt, pct_ge)),
        ('Nhóm các số lớn hơn hoặc bằng $%d$ chiếm $%d\\%%$ tổng số lượng phần tử của dãy' % (vals[2], pct_ge + 10),
         'Sai. Tỉ lệ đúng là $\\dfrac{%d}{20} \\cdot 100\\%% = %d\\%%$.' % (ge_cnt, pct_ge)),
    )
    p4 = (
        ('\\True Tổng giá trị của cả $20$ số trong dãy bằng $%d$' % tot_sum,
         'Đúng. Tổng các số bằng $%d \\cdot %d + %d \\cdot %d + %d \\cdot %d + %d \\cdot %d = %d$.' % (vals[0], freqs[0], vals[1], freqs[1], vals[2], freqs[2], vals[3], freqs[3], tot_sum)),
        ('Tổng giá trị của cả $20$ số trong dãy bằng $%d$' % (tot_sum + 10),
         'Sai. Tổng đúng của $20$ số là $%d$.' % tot_sum),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
