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


def bt_dang8_p2_b1_c9_ds6(self):
    seq = [random.randint(10, 40) for _ in range(8)]
    mx = max(seq)
    mn = min(seq)
    t1, t2 = 18, 30
    in_range = [v for v in seq if t1 <= v <= t2]
    ge_25 = [v for v in seq if v >= 25]
    seq_txt = '; '.join('$%d$' % v for v in seq)
    noidungcauhoi = ('Cho dãy gồm $8$ số liệu thống kê kết quả đo đại lượng $X$ như sau:\\\\\n%s' % seq_txt)
    p1 = (
        ('\\True Giá trị lớn nhất trong dãy số liệu là $%d$ và giá trị nhỏ nhất là $%d$' % (mx, mn),
         'Đúng. Trong các số %s, lớn nhất là $%d$ và nhỏ nhất là $%d$.' % (seq_txt, mx, mn)),
        ('Giá trị lớn nhất trong dãy số liệu là $%d$' % (mx - 1),
         'Sai. Giá trị lớn nhất trong dãy là $%d$.' % mx),
    )
    p2 = (
        ('\\True Hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất bằng $%d$' % (mx - mn),
         'Đúng. Hiệu là $%d - %d = %d$.' % (mx, mn, mx - mn)),
        ('Hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất bằng $%d$' % (mx - mn + 4),
         'Sai. Hiệu đúng bằng $%d - %d = %d$.' % (mx, mn, mx - mn)),
    )
    p3 = (
        ('\\True Có đúng $%d$ số liệu nằm trong đoạn từ $%d$ đến $%d$ (kể cả hai đầu)' % (len(in_range), t1, t2),
         'Đúng. Các số liệu thỏa mãn $%d \\le x \\le %d$ gồm $%d$ số: %s.' % (t1, t2, len(in_range), ', '.join('$%d$' % v for v in in_range) if in_range else 'không có số nào')),
        ('Có đúng $%d$ số liệu nằm trong đoạn từ $%d$ đến $%d$ (kể cả hai đầu)' % ((len(in_range) + 2) if len(in_range) <= 6 else 0, t1, t2),
         'Sai. Đếm trực tiếp trong dãy chỉ có đúng $%d$ số thỏa mãn.' % len(in_range)),
    )
    p4 = (
        ('\\True Có tất cả $%d$ số liệu lớn hơn hoặc bằng $25$' % len(ge_25),
         'Đúng. Các số lớn hơn hoặc bằng $25$ gồm $%d$ số: %s.' % (len(ge_25), ', '.join('$%d$' % v for v in ge_25) if ge_25 else 'không có')),
        ('Mọi số liệu trong dãy đều là số âm hoặc không phải số',
         'Sai. Cả $8$ giá trị đều là số tự nhiên dương (số liệu).'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
