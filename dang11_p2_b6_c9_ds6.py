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
def bt_dang11_p2_b6_c9_ds6(self):
    pool = [2, 3, 4, 6, 8, 9]
    while True:
        draws = [random.choice(pool) for _ in range(20)]
        k_pr = sum(1 for v in draws if v in (2, 3))
        k_m3 = sum(1 for v in draws if v % 3 == 0)
        k_d12 = sum(1 for v in draws if 12 % v == 0)
        k_ev = sum(1 for v in draws if v % 2 == 0)
        if 3 <= k_pr <= 14 and 3 <= k_m3 <= 16 and k_pr != k_m3 and k_ev != 10:
            break
    f_pr = Fraction(k_pr, 20)
    f_m3 = Fraction(k_m3, 20)
    dec_d12 = _fmt_dec(Decimal(k_d12) / Decimal(20))
    pct_ev = k_ev * 5
    noidungcauhoi = (
        'Một hộp chứa các thẻ ghi số thuộc tập $\\{2; 3; 4; 6; 8; 9\\}$. Rút ngẫu nhiên $1$ thẻ rồi trả lại hộp, thực hiện $20$ lần thu được dãy kết quả:\\\\\n'
        '$%s$.\\\\\n'
        'Xét tính đúng sai của các khẳng định sau:'
    ) % ('; '.join(str(x) for x in draws))
    pairs = [
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Rút được thẻ ghi số nguyên tố” là $\\dfrac{%d}{%d}$' % (f_pr.numerator, f_pr.denominator),
             'Đúng. Các số nguyên tố trong tập là $2; 3$, xuất hiện $%d$ lần, nên tỉ số là $\\dfrac{%d}{20} = \\dfrac{%d}{%d}$.' % (k_pr, k_pr, f_pr.numerator, f_pr.denominator)),
            ('Xác suất thực nghiệm của sự kiện “Rút được thẻ ghi số nguyên tố” là $\\dfrac{%d}{%d}$' % (Fraction(k_pr + draws.count(9), 20).numerator, Fraction(k_pr + draws.count(9), 20).denominator) if draws.count(9) > 0 else 'Xác suất thực nghiệm của sự kiện “Rút được thẻ ghi số nguyên tố” là $0$',
             'Sai. Chỉ có $2$ và $3$ là số nguyên tố ($9$ là hợp số).'),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Số trên thẻ chia hết cho $3$” là $\\dfrac{%d}{%d}$' % (f_m3.numerator, f_m3.denominator),
             'Đúng. Các số chia hết cho $3$ là $3; 6; 9$, xuất hiện $%d$ lần, tỉ số $\\dfrac{%d}{20} = \\dfrac{%d}{%d}$.' % (k_m3, k_m3, f_m3.numerator, f_m3.denominator)),
            ('Xác suất thực nghiệm của sự kiện “Số trên thẻ chia hết cho $3$” là $\\dfrac{%d}{20}$' % (20 - k_m3),
             'Sai. Phải đếm số lần ra $3; 6; 9$ là $%d$ lần.' % k_m3),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Số trên thẻ là ước của $12$” viết dưới dạng số thập phân là $%s$' % dec_d12,
             'Đúng. Các ước của $12$ trong tập là $2; 3; 4; 6$, xuất hiện $%d$ lần, $\\dfrac{%d}{20} = %s$.' % (k_d12, k_d12, dec_d12)),
            ('Xác suất thực nghiệm của sự kiện “Số trên thẻ là ước của $12$” bằng $%s$' % _fmt_dec(Decimal(20 - k_d12) / Decimal(20)),
             'Sai. Có $%d$ lần ra ước của $12$, xác suất là $%s$.' % (k_d12, dec_d12)),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Rút được thẻ ghi số chẵn” bằng $%d\\%%$' % pct_ev,
             'Đúng. Các số chẵn ($2; 4; 6; 8$) xuất hiện $%d$ lần, chiếm $\\dfrac{%d}{20} = %d\\%%$.' % (k_ev, k_ev, pct_ev)),
            ('Xác suất thực nghiệm của sự kiện “Rút được thẻ ghi số chẵn” bằng $50\\%$',
             'Sai. Đếm được $%d$ số chẵn trong $20$ lần nên bằng $%d\\%%$.' % (k_ev, pct_ev)),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
