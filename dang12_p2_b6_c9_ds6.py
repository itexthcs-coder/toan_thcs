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
def bt_dang12_p2_b6_c9_ds6(self):
    while True:
        b = random.choice([4, 5, 8, 10])
        a = random.randint(1, b - 1)
        if math.gcd(a, b) != 1:
            continue
        mul = random.randint(3, 6)
        n0, k0 = b * mul, a * mul
        m = random.choice([10, 20, 25, 30])
        r = random.randint(2, m - 2)
        n_tot = n0 + m
        k_tot = k0 + r
        f0 = Fraction(a, b)
        f_tot = Fraction(k_tot, n_tot)
        if 20 <= n0 <= 60 and n_tot <= 100 and f0 != f_tot:
            break
    pct_diff_txt = 'tăng lên' if f_tot > f0 else 'giảm xuống'
    s_f0 = '\\dfrac{%d}{%d}' % (a, b)
    s_ftot = '\\dfrac{%d}{%d}' % (f_tot.numerator, f_tot.denominator)
    s_fr = '\\dfrac{%d}{%d}' % (Fraction(r, m).numerator, Fraction(r, m).denominator)
    noidungcauhoi = (
        'Trong $%d$ lần thực hiện đầu tiên của một thí nghiệm, xác suất thực nghiệm của sự kiện $E$ là $%s$. '
        'Sau đó, người ta thực hiện thêm $%d$ lần thí nghiệm nữa và ghi nhận thêm $%d$ lần sự kiện $E$ xảy ra. Xét tính đúng sai của các khẳng định sau:'
    ) % (n0, s_f0, m, r)
    pairs = [
        [
            ('\\True Trong $%d$ lần thực hiện đầu tiên, sự kiện $E$ xảy ra $%d$ lần' % (n0, k0),
             'Đúng. $%d \\cdot %s = %d$ (lần).' % (n0, s_f0, k0)),
            ('Trong $%d$ lần thực hiện đầu tiên, sự kiện $E$ xảy ra $%d$ lần' % (n0, n0 - k0),
             'Sai. Số lần xảy ra là $%d \\cdot %s = %d$.' % (n0, s_f0, k0)),
        ],
        [
            ('\\True Sau cả hai giai đoạn, tổng số lần sự kiện $E$ xảy ra là $%d$ lần trong $%d$ lần thực hiện' % (k_tot, n_tot),
             'Đúng. $%d + %d = %d$ lần xảy ra trên tổng $%d + %d = %d$ lần.' % (k0, r, k_tot, n0, m, n_tot)),
            ('Sau cả hai giai đoạn, tổng số lần sự kiện $E$ xảy ra là $%d$ lần' % (k0 + m),
             'Sai. Cộng thêm $%d$ lần ở giai đoạn hai, nên tổng là $%d + %d = %d$.' % (r, k0, r, k_tot)),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện $E$ tính chung trên toàn bộ $%d$ lần thử là $%s$' % (n_tot, s_ftot),
             'Đúng. Tỉ số là $\\dfrac{%d}{%d} = %s$.' % (k_tot, n_tot, s_ftot)),
            ('Xác suất thực nghiệm của sự kiện $E$ tính riêng trong $%d$ lần sau bằng $%s$' % (m, s_ftot),
             'Sai. Xác suất trong $%d$ lần sau là $\\dfrac{%d}{%d} = %s$.' % (m, r, m, s_fr)),
        ],
        [
            ('\\True Sau khi thực hiện thêm $%d$ lần, xác suất thực nghiệm của $E$ đã %s so với ban đầu' % (m, pct_diff_txt),
             'Đúng. So sánh $%s$ với $%s$ thấy xác suất thực nghiệm đã %s.' % (s_ftot, s_f0, pct_diff_txt)),
            ('Sau khi thực hiện thêm $%d$ lần, xác suất thực nghiệm của $E$ luôn giữ nguyên bằng $%s$' % (m, s_f0),
             'Sai. Giá trị mới $%s$ khác với $%s$.' % (s_ftot, s_f0)),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
