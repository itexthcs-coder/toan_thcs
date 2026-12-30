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
def bt_dang6_p2_b6_c9_ds6(self):
    syms = ['A', 'B', 'C', 'D']
    while True:
        n = random.choice([40, 50, 80, 100])
        ca = random.randint(6, n // 3)
        cb = random.randint(6, n // 3)
        cc = random.randint(6, n // 3)
        cd = n - (ca + cb + cc)
        if cd >= 6 and len({ca, cb, cc, cd}) >= 3:
            break
    fd = Fraction(cd, n)
    fnot_a = Fraction(n - ca, n)
    s_fd = '\\dfrac{%d}{%d}' % (fd.numerator, fd.denominator)
    s_fnot_a = '\\dfrac{%d}{%d}' % (fnot_a.numerator, fnot_a.denominator)
    pct_d = _fmt_dec(Decimal(cd * 100) / Decimal(n))
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\nKí hiệu & $A$ & $B$ & $C$ & $D$ \\\\\n\\hline\nSố lần & $%d$ & $%d$ & $%d$ & $?$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (ca, cb, cc)
    noidungcauhoi = 'Thực hiện $%d$ lần rút thẻ có hoàn lại từ hộp gồm $4$ loại thẻ $A, B, C, D$ và lập bảng thống kê (còn thiếu số lần của thẻ $D$):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % (n, tbl)
    pairs = [
        [
            ('\\True Số lần rút được thẻ loại $D$ là $%d$ lần' % cd,
             'Đúng. Số lần rút thẻ $D$ là $%d - (%d + %d + %d) = %d$.' % (n, ca, cb, cc, cd)),
            ('Số lần rút được thẻ loại $D$ là $%d$ lần' % (cd + 2),
             'Sai. Tính đúng: $%d - %d = %d$.' % (n, ca + cb + cc, cd)),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện rút được thẻ $D$ là $%s$ (hay $%s\\%%$)' % (s_fd, pct_d),
             'Đúng. $\\dfrac{%d}{%d} = %s = %s\\%%$.' % (cd, n, s_fd, pct_d)),
            ('Xác suất thực nghiệm của sự kiện rút được thẻ $D$ là $\\dfrac{%d}{%d}$' % (cd, ca + cb + cc),
             'Sai. Phải chia cho tổng số lần thực hiện $%d$, không chia cho $%d$.' % (n, ca + cb + cc)),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Không rút được thẻ $A$” là $%s$' % s_fnot_a,
             'Đúng. Số lần không ra $A$ là $%d - %d = %d$, xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s$.' % (n, ca, n - ca, n - ca, n, s_fnot_a)),
            ('Xác suất thực nghiệm của sự kiện “Không rút được thẻ $A$” bằng $\\dfrac{%d}{%d}$' % (ca, n),
             'Sai. Đó là xác suất rút được thẻ $A$; không phải $A$ là $%s$.' % s_fnot_a),
        ],
        [
            ('\\True Tổng các xác suất thực nghiệm của bốn kết quả $A, B, C, D$ luôn bằng $1$',
             'Đúng. Tổng bốn xác suất bằng $\\dfrac{%d + %d + %d + %d}{%d} = \\dfrac{%d}{%d} = 1$.' % (ca, cb, cc, cd, n, n, n)),
            ('Tổng các xác suất thực nghiệm của bốn kết quả $A, B, C, D$ nhỏ hơn $1$ vì thiếu dữ liệu ban đầu',
             'Sai. Cộng đủ cả bốn loại kết quả luôn cho tổng đúng bằng $1$.'),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
