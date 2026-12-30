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


def bt_dang7_p2_b1_c9_ds6(self):
    n_tot = random.choice([45, 60, 75, 90])
    a = random.choice([15, 20, 25])
    while a >= n_tot - 12:
        a = 15
    rem = n_tot - a
    # chia rem cho B va C sao cho C = k * B
    k = random.choice([2, 4]) if rem % 3 == 0 or rem % 5 == 0 else 1
    if rem % 3 == 0:
        k = 2
    elif rem % 5 == 0:
        k = 4
    elif rem % 2 == 0:
        k = 1
    b = rem // (k + 1)
    c = rem - b
    noidungcauhoi = (
        'Bảng sau thống kê số lần xuất hiện của ba mã kí hiệu $A, B, C$ trong $%d$ phép thử, biết số lần xuất hiện của mã $C$ gấp $%d$ lần của mã $B$:%s\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\n'
        'Mã kí hiệu & $A$ & $B$ & $C$ \\\\\n'
        '\\hline\n'
        'Số lần & $%d$ & $?$ & $?$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (n_tot, k, '', a) if k > 1 else (
        'Bảng sau thống kê số lần xuất hiện của ba mã kí hiệu $A, B, C$ trong $%d$ phép thử, biết mã $B$ và mã $C$ có số lần xuất hiện bằng nhau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\n'
        'Mã kí hiệu & $A$ & $B$ & $C$ \\\\\n'
        '\\hline\n'
        'Số lần & $%d$ & $?$ & $?$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (n_tot, a)
    p1 = (
        ('\\True Tổng số lần xuất hiện của hai mã $B$ và $C$ là $%d$ lần' % rem,
         'Đúng. Tổng của $B$ và $C$ bằng $%d - %d = %d$.' % (n_tot, a, rem)),
        ('Tổng số lần xuất hiện của hai mã $B$ và $C$ là $%d$ lần' % (rem + 5),
         'Sai. $%d - %d = %d$.' % (n_tot, a, rem)),
    )
    p2 = (
        ('\\True Giá trị thích hợp điền vào ô của mã $B$ là $%d$' % b,
         'Đúng. Chia $%d$ thành $%d + 1 = %d$ phần bằng nhau, mã $B$ chiếm $1$ phần là $%d : %d = %d$.' % (rem, k, k + 1, rem, k + 1, b)),
        ('Giá trị thích hợp điền vào ô của mã $B$ là $%d$' % (b + 3),
         'Sai. Giá trị của mã $B$ là $%d$.' % b),
    )
    p3 = (
        ('\\True Giá trị thích hợp điền vào ô của mã $C$ là $%d$' % c,
         'Đúng. Số lần của mã $C$ là $%d - %d = %d$.' % (rem, b, c)),
        ('Mã $C$ xuất hiện ít lần hơn mã $B$' if c >= b else 'Mã $C$ xuất hiện nhiều hơn mã $B$',
         'Sai. Số lần của $C$ là $%d$ còn của $B$ là $%d$.' % (c, b)),
    )
    mx_v = max(a, b, c)
    mn_v = min(a, b, c)
    p4 = (
        ('\\True Hiệu giữa số lần lớn nhất và nhỏ nhất trong ba mã là $%d$' % (mx_v - mn_v),
         'Đúng. Ba số lần là $%d, %d, %d$ nên hiệu là $%d - %d = %d$.' % (a, b, c, mx_v, mn_v, mx_v - mn_v)),
        ('Tổng số lần của mã $A$ và mã $B$ lớn hơn tổng của toàn bảng',
         'Sai. Mã $C$ có $%d > 0$ nên $A + B < A + B + C$.' % c),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
