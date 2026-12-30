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
def bt_dang8_p2_b6_c9_ds6(self):
    while True:
        n = random.choice([80, 100])
        weights = [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
        cnts = [max(1, round(n * w / 36.0) + random.randint(-1, 1)) for w in weights]
        cnts[5] += (n - sum(cnts))
        if min(cnts) >= 1 and sum(cnts) == n:
            # sums index s-2 for s in 2..12
            k_gt7 = sum(cnts[6:])       # sums 8..12
            k_even = sum(cnts[0::2])    # sums 2,4,6,8,10,12
            primes_set = {2, 3, 5, 7, 11}
            k_prime = sum(cnts[s - 2] for s in range(2, 13) if s in primes_set)
            if k_gt7 != k_even and k_prime != k_gt7:
                break
    hdr_s = ' & '.join('$%d$' % s for s in range(2, 13))
    cnt_s = ' & '.join('$%d$' % c for c in cnts)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|c|c|c|c|c|}\n'
        '\\hline\nTổng & %s \\\\\n\\hline\nSố lần & %s \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (hdr_s, cnt_s)
    f_gt7 = Fraction(k_gt7, n)
    f_even = Fraction(k_even, n)
    f_prime = Fraction(k_prime, n)
    s_gt7 = '\\dfrac{%d}{%d}' % (f_gt7.numerator, f_gt7.denominator)
    s_even = '\\dfrac{%d}{%d}' % (f_even.numerator, f_even.denominator)
    s_prime = '\\dfrac{%d}{%d}' % (f_prime.numerator, f_prime.denominator)
    noidungcauhoi = 'Gieo đồng thời hai con xúc xắc cân đối $%d$ lần và thống kê theo tổng số chấm như bảng sau:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % (n, tbl)
    pairs = [
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Tổng số chấm lớn hơn $7$” là $%s$' % s_gt7,
             'Đúng. Số lần tổng từ $8$ đến $12$ là $%d$, nên xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s$.' % (k_gt7, k_gt7, n, s_gt7)),
            ('Xác suất thực nghiệm của sự kiện “Tổng số chấm lớn hơn $7$” là $\\dfrac{%d}{%d}$' % (k_gt7 + cnts[5], n),
             'Sai. Tổng bằng $7$ không lớn hơn $7$; chỉ tính các tổng từ $8$ đến $12$ ($%d$ lần).' % k_gt7),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Tổng số chấm là số chẵn” là $%s$' % s_even,
             'Đúng. Tổng các lần ứng với tổng $2; 4; 6; 8; 10; 12$ là $%d$, tỉ số $\\dfrac{%d}{%d} = %s$.' % (k_even, k_even, n, s_even)),
            ('Xác suất thực nghiệm của sự kiện “Tổng số chấm là số chẵn” luôn bằng $0,5$ trong bảng trên' if f_even != Fraction(1, 2) else 'Xác suất thực nghiệm của sự kiện “Tổng số chấm là số lẻ” bằng $\\dfrac{1}{3}$',
             'Sai. Tính trực tiếp từ bảng thu được $%s$.' % s_even),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Tổng số chấm là số nguyên tố” là $%s$' % s_prime,
             'Đúng. Tổng các số nguyên tố $2; 3; 5; 7; 11$ xuất hiện $%d$ lần, xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s$.' % (k_prime, k_prime, n, s_prime)),
            ('Xác suất thực nghiệm của sự kiện “Tổng số chấm là số nguyên tố” có kể cả tổng bằng $9$ ($%d$ lần)' % cnts[7],
             'Sai. Số $9$ là hợp số, không phải số nguyên tố.'),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Tổng số chấm bằng $1$” bằng $0$',
             'Đúng. Mỗi mặt có ít nhất $1$ chấm nên tổng tối thiểu bằng $2$, không bao giờ bằng $1$.'),
            ('Xác suất thực nghiệm của sự kiện “Tổng số chấm nhỏ hơn $13$” bằng $\\dfrac{11}{12}$',
             'Sai. Mọi tổng từ $2$ đến $12$ đều nhỏ hơn $13$ nên xác suất thực nghiệm bằng $1$.'),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
