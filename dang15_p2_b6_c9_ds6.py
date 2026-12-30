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
def bt_dang15_p2_b6_c9_ds6(self):
    while True:
        n1 = random.choice([40, 50])
        n2 = random.choice([50, 80, 100])
        k1 = random.randint(int(0.3 * n1), int(0.75 * n1))
        k2 = random.randint(int(0.3 * n2), int(0.75 * n2))
        d1 = Decimal(k1) / Decimal(n1)
        d2 = Decimal(k2) / Decimal(n2)
        s1 = format(d1.normalize(), 'f')
        s2 = format(d2.normalize(), 'f')
        if d1 != d2 and ('.' not in s1 or len(s1.split('.')[1]) <= 2) and ('.' not in s2 or len(s2.split('.')[1]) <= 2):
            diff = abs(d1 - d2)
            sd = format(diff.normalize(), 'f')
            fp = Fraction(k1 + k2, n1 + n2)
            if ('.' not in sd or len(sd.split('.')[1]) <= 2) and diff >= Decimal('0.05'):
                break
    d1_s = _fmt_dec(d1)
    d2_s = _fmt_dec(d2)
    diff_s = _fmt_dec(diff)
    thr = Decimal('0.15')
    cmp_ok = (diff > thr)
    s_fp = '\\dfrac{%d}{%d}' % (fp.numerator, fp.denominator)
    noidungcauhoi = (
        'Thực hiện cùng một thí nghiệm ngẫu nhiên qua hai dãy độc lập để theo dõi sự kiện $E$: '
        'dãy $I$ thực hiện $%d$ lần thì $E$ xảy ra $%d$ lần; dãy $II$ thực hiện $%d$ lần thì $E$ xảy ra $%d$ lần. Xét tính đúng sai của các khẳng định sau:'
    ) % (n1, k1, n2, k2)
    pairs = [
        [
            ('\\True Xác suất thực nghiệm của $E$ ở dãy $I$ viết dưới dạng số thập phân là $%s$' % d1_s,
             'Đúng. $\\dfrac{%d}{%d} = %s$.' % (k1, n1, d1_s)),
            ('Xác suất thực nghiệm của $E$ ở dãy $I$ viết dưới dạng số thập phân là $%s$' % _fmt_dec(Decimal(1) - d1),
             'Sai. Giá trị đúng là $\\dfrac{%d}{%d} = %s$.' % (k1, n1, d1_s)),
        ],
        [
            ('\\True Xác suất thực nghiệm của $E$ ở dãy $II$ viết dưới dạng số thập phân là $%s$' % d2_s,
             'Đúng. $\\dfrac{%d}{%d} = %s$.' % (k2, n2, d2_s)),
            ('Xác suất thực nghiệm của $E$ ở dãy $II$ viết dưới dạng số thập phân là $%s$' % _fmt_dec(d2 + Decimal('0.1') if d2 <= Decimal('0.85') else d2 - Decimal('0.1')),
             'Sai. Giá trị đúng là $\\dfrac{%d}{%d} = %s$.' % (k2, n2, d2_s)),
        ],
        [
            ('\\True Độ chênh lệch giữa hai xác suất thực nghiệm của dãy $I$ và dãy $II$ là $%s$ (nên %s $0,15$)' % (diff_s, 'lớn hơn' if cmp_ok else 'không vượt quá'),
             'Đúng. $|%s - %s| = %s$.' % (d1_s, d2_s, diff_s)),
            ('Độ chênh lệch giữa hai xác suất thực nghiệm ở hai dãy luôn lớn hơn $0,5$',
             'Sai. Độ chênh lệch chỉ bằng $|%s - %s| = %s$.' % (d1_s, d2_s, diff_s)),
        ],
        [
            ('\\True Khi tổng hợp cả hai dãy ($%d$ lần thử), xác suất thực nghiệm chung là $%s$' % (n1 + n2, s_fp),
             'Đúng. Tổng cộng $%d + %d = %d$ lần xảy ra trên $%d + %d = %d$ lần thử, tỉ số là $%s$.' % (k1, k2, k1 + k2, n1, n2, n1 + n2, s_fp)),
            ('Khi tổng hợp cả hai dãy, xác suất thực nghiệm chung bằng trung bình cộng $\\dfrac{%s + %s}{2}$' % (d1_s, d2_s) if Fraction(k1, n1) + Fraction(k2, n2) != 2 * fp else 'Khi tổng hợp cả hai dãy, xác suất thực nghiệm bằng $0$',
             'Sai. Vì $n_1 \\ne n_2$ hoặc tổng hợp đúng phải chia tổng số lần xảy ra cho tổng số lần thử là $%s$.' % s_fp),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
