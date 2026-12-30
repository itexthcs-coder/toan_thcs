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
def bt_dang14_p2_b6_c9_ds6(self):
    while True:
        n = random.choice([40, 50, 80, 100])
        c_ss = random.randint(6, n // 3)
        c_sn = random.randint(6, n // 3)
        c_ns = random.randint(6, n // 3)
        c_nn = n - (c_ss + c_sn + c_ns)
        if c_nn >= 6 and (c_ss + c_nn) != (c_sn + c_ns):
            break
    k_same = c_ss + c_nn
    k_atleast_n = n - c_ss
    k_first_s = c_ss + c_sn
    k_one_s = c_sn + c_ns
    f_same = Fraction(k_same, n)
    f_atn = Fraction(k_atleast_n, n)
    f_fs = Fraction(k_first_s, n)
    pct_one_s = _fmt_dec(Decimal(k_one_s * 100) / Decimal(n))
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\nKết quả & $(S; S)$ & $(S; N)$ & $(N; S)$ & $(N; N)$ \\\\\n\\hline\nSố lần & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (c_ss, c_sn, c_ns, c_nn)
    s_same = '\\dfrac{%d}{%d}' % (f_same.numerator, f_same.denominator)
    s_atn = '\\dfrac{%d}{%d}' % (f_atn.numerator, f_atn.denominator)
    s_fs = '\\dfrac{%d}{%d}' % (f_fs.numerator, f_fs.denominator)
    noidungcauhoi = 'Tung đồng thời hai đồng xu cân đối phân biệt (thứ nhất và thứ hai) qua $%d$ lần và ghi lại bảng kết quả ($S$: sấp, $N$: ngửa):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % (n, tbl)
    pairs = [
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Hai đồng xu ra cùng mặt” là $%s$' % s_same,
             'Đúng. Hai đồng xu cùng mặt ở $(S; S)$ và $(N; N)$: $%d + %d = %d$ lần, tỉ số $\\dfrac{%d}{%d} = %s$.' % (c_ss, c_nn, k_same, k_same, n, s_same)),
            ('Xác suất thực nghiệm của sự kiện “Hai đồng xu ra cùng mặt” là $\\dfrac{%d}{%d}$' % (Fraction(c_nn, n).numerator, Fraction(c_nn, n).denominator),
             'Sai. Phải tính cả $(S; S)$ và $(N; N)$, được $%s$.' % s_same),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Có ít nhất một đồng xu ra mặt Ngửa” là $%s$' % s_atn,
             'Đúng. Có $%d - %d = %d$ lần có ít nhất một mặt $N$, tỉ số $\\dfrac{%d}{%d} = %s$.' % (n, c_ss, k_atleast_n, k_atleast_n, n, s_atn)),
            ('Xác suất thực nghiệm của sự kiện “Có ít nhất một đồng xu ra mặt Ngửa” là $\\dfrac{%d}{%d}$' % (c_nn, n),
             'Sai. Cần tính cả $(S; N)$, $(N; S)$ và $(N; N)$, được $%s$.' % s_atn),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Đồng xu thứ nhất ra mặt Sấp” là $%s$' % s_fs,
             'Đúng. Các kết quả đồng xu thứ nhất ra $S$ là $(S; S)$ và $(S; N)$, gồm $%d + %d = %d$ lần, xác suất là $%s$.' % (c_ss, c_sn, k_first_s, s_fs)),
            ('Xác suất thực nghiệm của sự kiện “Đồng xu thứ nhất ra mặt Sấp” là $\\dfrac{%d}{%d}$' % (c_ss, n),
             'Sai. Còn trường hợp $(S; N)$ cũng có đồng xu thứ nhất ra $S$.'),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Có đúng một đồng xu ra mặt Sấp” bằng $%s\\%%$' % pct_one_s,
             'Đúng. Có đúng một mặt $S$ ứng với $(S; N)$ và $(N; S)$: $%d + %d = %d$ lần ($%s\\%%$).' % (c_sn, c_ns, k_one_s, pct_one_s)),
            ('Xác suất thực nghiệm của sự kiện “Có đúng một đồng xu ra mặt Sấp” bằng $%s\\%%$' % _fmt_dec(Decimal(k_same * 100) / Decimal(n)),
             'Sai. Phải đếm $(S; N)$ và $(N; S)$, được $%s\\%%$.' % pct_one_s),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
