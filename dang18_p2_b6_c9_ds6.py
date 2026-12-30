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
def bt_dang18_p2_b6_c9_ds6(self):
    while True:
        n = random.choice([50, 80, 100])
        cx = random.randint(int(0.25 * n), int(0.5 * n))
        cd = random.randint(int(0.15 * n), int(0.3 * n))
        ct = random.randint(int(0.1 * n), int(0.25 * n))
        cv = n - (cx + cd + ct)
        if cv >= 6 and len({cx, cd, ct, cv}) >= 3:
            break
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\nMàu bóng & Xanh & Đỏ & Tím & Vàng \\\\\n\\hline\nSố lần & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (cx, cd, ct, cv)
    fx = Fraction(cx, n)
    fno_d = Fraction(n - cd, n)
    fxv = Fraction(cx + cv, n)
    s_fx = '\\dfrac{%d}{%d}' % (fx.numerator, fx.denominator)
    s_fnod = '\\dfrac{%d}{%d}' % (fno_d.numerator, fno_d.denominator)
    s_fxv = '\\dfrac{%d}{%d}' % (fxv.numerator, fxv.denominator)
    pct_x = _fmt_dec(Decimal(cx * 100) / Decimal(n))
    noidungcauhoi = 'Một thùng kín đựng các quả bóng màu xanh, đỏ, tím, vàng có cùng kích thước. Bình lấy ngẫu nhiên $1$ quả bóng, ghi màu rồi trả lại thùng; thực hiện $%d$ lần được bảng kết quả:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % (n, tbl)
    pairs = [
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Bình lấy được quả bóng màu xanh” là $%s$ (hay $%s\\%%$)' % (s_fx, pct_x),
             'Đúng. Màu xanh xuất hiện $%d$ lần trong $%d$ lượt nên xác suất là $\\dfrac{%d}{%d} = %s = %s\\%%$.' % (cx, n, cx, n, s_fx, pct_x)),
            ('Xác suất thực nghiệm của sự kiện “Bình lấy được quả bóng màu xanh” là $\\dfrac{1}{4}$ vì có $4$ màu bóng',
             'Sai. Phải tính từ kết quả thực nghiệm $\\dfrac{%d}{%d} = %s$.' % (cx, n, s_fx)),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Quả bóng lấy ra không phải màu đỏ” là $%s$' % s_fnod,
             'Đúng. Số lần không ra màu đỏ là $%d - %d = %d$, xác suất là $\\dfrac{%d}{%d} = %s$.' % (n, cd, n - cd, n - cd, n, s_fnod)),
            ('Xác suất thực nghiệm của sự kiện “Quả bóng lấy ra không phải màu đỏ” là $\\dfrac{%d}{%d}$' % (cd, n),
             'Sai. $\\dfrac{%d}{%d}$ là xác suất lấy được bóng đỏ; không phải đỏ là $%s$.' % (cd, n, s_fnod)),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Lấy được quả bóng màu trắng” bằng $0$',
             'Đúng. Trong thùng không có quả bóng nào màu trắng nên số lần xảy ra bằng $0$.'),
            ('Vì có nhiều quả bóng trong thùng nên có thể xảy ra xác suất thực nghiệm lấy được bóng màu trắng bằng $\\dfrac{1}{%d}$' % n,
             'Sai. Bóng màu trắng không có trong thùng nên xác suất luôn bằng $0$.'),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Lấy được bóng màu xanh hoặc màu vàng” là $%s$' % s_fxv,
             'Đúng. Tổng số lần ra xanh hoặc vàng là $%d + %d = %d$, xác suất là $\\dfrac{%d}{%d} = %s$.' % (cx, cv, cx + cv, cx + cv, n, s_fxv)),
            ('Xác suất thực nghiệm của sự kiện “Lấy được bóng màu xanh hoặc màu vàng” là $\\dfrac{%d}{%d}$' % (abs(cx - cv) if cx != cv else 1, n),
             'Sai. Phải lấy tổng số lần xanh và vàng chia cho $%d$, được $%s$.' % (n, s_fxv)),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
