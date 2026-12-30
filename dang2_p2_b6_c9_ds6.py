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
def bt_dang2_p2_b6_c9_ds6(self):
    while True:
        n = random.choice([25, 40, 50, 80, 100])
        k = random.randint(5, n - 5)
        fr = Fraction(k, n)
        dec = Decimal(k) / Decimal(n)
        pct = Decimal(k * 100) / Decimal(n)
        s_dec = format(dec.normalize(), 'f')
        s_pct = format(pct.normalize(), 'f')
        if ('.' not in s_dec or len(s_dec.split('.')[1]) <= 2) and ('.' not in s_pct or len(s_pct.split('.')[1]) <= 1) and k != n - k:
            break
    fr_s = '\\dfrac{%d}{%d}' % (fr.numerator, fr.denominator)
    fr_w = '\\dfrac{%d}{%d}' % (fr.numerator, fr.denominator + 1)
    dec_s = _fmt_dec(dec)
    dec_w = _fmt_dec(dec + Decimal('0.05') if dec <= Decimal('0.9') else dec - Decimal('0.05'))
    pct_s = _fmt_dec(pct)
    pct_w = _fmt_dec(Decimal(100) - pct)
    fr_comp = Fraction(n - k, n)
    comp_s = '\\dfrac{%d}{%d}' % (fr_comp.numerator, fr_comp.denominator)
    noidungcauhoi = 'Thực hiện thí nghiệm rút thẻ có hoàn lại $%d$ lần và thấy sự kiện $E$ xảy ra $%d$ lần. Xét tính đúng sai của các khẳng định sau:' % (n, k)
    pairs = [
        [
            ('\\True Xác suất thực nghiệm của sự kiện $E$ viết dưới dạng phân số tối giản là $%s$' % fr_s,
             'Đúng. Ta có $\\dfrac{%d}{%d} = %s$.' % (k, n, fr_s)),
            ('Xác suất thực nghiệm của sự kiện $E$ viết dưới dạng phân số tối giản là $%s$' % fr_w,
             'Sai. Rút gọn đúng là $\\dfrac{%d}{%d} = %s$.' % (k, n, fr_s)),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện $E$ viết dưới dạng số thập phân là $%s$' % dec_s,
             'Đúng. Chia ra số thập phân: $\\dfrac{%d}{%d} = %s$.' % (k, n, dec_s)),
            ('Xác suất thực nghiệm của sự kiện $E$ viết dưới dạng số thập phân là $%s$' % dec_w,
             'Sai. Kết quả đúng là $\\dfrac{%d}{%d} = %s$.' % (k, n, dec_s)),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện $E$ bằng $%s\\%%$' % pct_s,
             'Đúng. $\\dfrac{%d}{%d} = %s\\%%$.' % (k, n, pct_s)),
            ('Xác suất thực nghiệm của sự kiện $E$ bằng $%s\\%%$' % pct_w,
             'Sai. Tỉ số phần trăm đúng của $E$ là $%s\\%%$.' % pct_s),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “$E$ không xảy ra” là $%s$' % comp_s,
             'Đúng. Có $%d - %d = %d$ lần $E$ không xảy ra nên xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s$.' % (n, k, n - k, n - k, n, comp_s)),
            ('Xác suất thực nghiệm của sự kiện “$E$ không xảy ra” bằng $1 + %s$' % fr_s,
             'Sai. Phải lấy $1 - %s = %s$.' % (fr_s, comp_s)),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
