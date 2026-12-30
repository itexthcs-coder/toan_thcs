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
def bt_dang5_p2_b6_c9_ds6(self):
    while True:
        n = random.choice([80, 100])
        base = [random.randint(8, n // 4) for _ in range(5)]
        c6 = n - sum(base)
        cnts = base + [c6]
        if c6 >= 8:
            k_even = cnts[1] + cnts[3] + cnts[5]
            k_prime = cnts[1] + cnts[2] + cnts[4]
            k_div3 = cnts[2] + cnts[5]
            k_ge5 = cnts[4] + cnts[5]
            if k_even != k_prime and k_div3 != k_ge5:
                break
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|}\n'
        '\\hline\nSố chấm & $1$ & $2$ & $3$ & $4$ & $5$ & $6$ \\\\\n\\hline\nSố lần & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % tuple(cnts)
    f_even = Fraction(k_even, n)
    f_prime = Fraction(k_prime, n)
    f_div3 = Fraction(k_div3, n)
    f_ge5 = Fraction(k_ge5, n)
    pct_even = _fmt_dec(Decimal(k_even * 100) / Decimal(n))
    pct_div3 = _fmt_dec(Decimal(k_div3 * 100) / Decimal(n))
    dec_ge5 = _fmt_dec(Decimal(k_ge5) / Decimal(n))
    s_prime = '\\dfrac{%d}{%d}' % (f_prime.numerator, f_prime.denominator)
    s_prime_wrong = '\\dfrac{%d}{%d}' % (Fraction(k_prime + cnts[0], n).numerator, Fraction(k_prime + cnts[0], n).denominator)
    noidungcauhoi = 'Gieo một con xúc xắc cân đối $%d$ lần và ghi lại kết quả như bảng sau:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % (n, tbl)
    pairs = [
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Số chấm xuất hiện là số chẵn” bằng $%s\\%%$' % pct_even,
             'Đúng. Số lần ra mặt $2; 4; 6$ là $%d + %d + %d = %d$, nên xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s\\%%$.' % (cnts[1], cnts[3], cnts[5], k_even, k_even, n, pct_even)),
            ('Xác suất thực nghiệm của sự kiện “Số chấm xuất hiện là số chẵn” là $\\dfrac{%d}{%d}$' % (n - k_even, n),
             'Sai. Phải đếm mặt $2; 4; 6$, có $%d$ lần ($%s\\%%$).' % (k_even, pct_even)),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Số chấm xuất hiện là số nguyên tố” là $%s$' % s_prime,
             'Đúng. Các mặt nguyên tố là $2; 3; 5$, xuất hiện $%d + %d + %d = %d$ lần, xác suất là $\\dfrac{%d}{%d} = %s$.' % (cnts[1], cnts[2], cnts[4], k_prime, k_prime, n, s_prime)),
            ('Xác suất thực nghiệm của sự kiện “Số chấm xuất hiện là số nguyên tố” là $%s$ (tính cả mặt $1$ chấm)' % s_prime_wrong,
             'Sai. Số $1$ không phải số nguyên tố; chỉ tính $2; 3; 5$.'),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Số chấm chia hết cho $3$” bằng $%s\\%%$' % pct_div3,
             'Đúng. Các mặt chia hết cho $3$ là $3; 6$, xuất hiện $%d + %d = %d$ lần ($%s\\%%$).' % (cnts[2], cnts[5], k_div3, pct_div3)),
            ('Xác suất thực nghiệm của sự kiện “Số chấm chia hết cho $3$” bằng $\\dfrac{%d}{%d}$' % (cnts[2], n),
             'Sai. Còn mặt $6$ chấm cũng chia hết cho $3$.'),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Số chấm không nhỏ hơn $5$” viết dưới dạng số thập phân là $%s$' % dec_ge5,
             'Đúng. Mặt $5; 6$ xuất hiện $%d + %d = %d$ lần, tỉ số là $\\dfrac{%d}{%d} = %s$.' % (cnts[4], cnts[5], k_ge5, k_ge5, n, dec_ge5)),
            ('Xác suất thực nghiệm của sự kiện “Số chấm lớn hơn $5$” bằng $%s$' % dec_ge5,
             'Sai. Số chấm lớn hơn $5$ chỉ có mặt $6$ ($%d$ lần), không tính mặt $5$.' % cnts[5]),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
