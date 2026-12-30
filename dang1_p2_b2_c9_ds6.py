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


def bt_dang1_p2_b2_c9_ds6(self):
    syms = ['A', 'B', 'C', 'D']
    cnts = random.sample(range(3, 8), 4)
    raw = []
    for s, c in zip(syms, cnts):
        raw.extend([s] * c)
    random.shuffle(raw)
    tot = sum(cnts)
    mx = max(cnts)
    mn = min(cnts)
    mx_s = syms[cnts.index(mx)]
    mn_s = syms[cnts.index(mn)]
    raw_txt = ', '.join('$%s$' % ch for ch in raw)
    noidungcauhoi = (
        'Cho dãy dữ liệu gồm $%d$ kí tự được ghi lại như sau:\\\\\n%s.\\\\\n'
        'Xét bảng thống kê tần số xuất hiện của bốn kí tự $A, B, C, D$ từ dãy trên:'
    ) % (tot, raw_txt)
    p1 = (
        ('\\True Tổng số lần xuất hiện của cả bốn kí tự trong bảng thống kê bằng $%d$' % tot,
         'Đúng. Tổng các tần số bằng $%d + %d + %d + %d = %d$, đúng bằng số lượng kí tự của dãy.' % (cnts[0], cnts[1], cnts[2], cnts[3], tot)),
        ('Tổng số lần xuất hiện của cả bốn kí tự trong bảng thống kê bằng $%d$' % (tot + 2),
         'Sai. Dãy có tất cả $%d$ kí tự nên tổng tần số trong bảng bằng $%d$.' % (tot, tot)),
    )
    p2 = (
        ('\\True Kí tự xuất hiện nhiều nhất là $%s$ (với $%d$ lần) và ít nhất là $%s$ (với $%d$ lần)' % (mx_s, mx, mn_s, mn),
         'Đúng. Tần số từng kí tự là $A: %d, B: %d, C: %d, D: %d$, nên $%s$ nhiều nhất ($%d$) và $%s$ ít nhất ($%d$).' % (cnts[0], cnts[1], cnts[2], cnts[3], mx_s, mx, mn_s, mn)),
        ('Kí tự xuất hiện nhiều nhất là $%s$ (với $%d$ lần)' % (mn_s, mx),
         'Sai. Kí tự xuất hiện nhiều nhất là $%s$ với $%d$ lần, còn $%s$ xuất hiện ít nhất ($%d$ lần).' % (mx_s, mx, mn_s, mn)),
    )
    p3 = (
        ('\\True Hiệu số lần xuất hiện giữa kí tự nhiều nhất và ít nhất bằng $%d$' % (mx - mn),
         'Đúng. Hiệu số lần xuất hiện giữa $%s$ và $%s$ là $%d - %d = %d$.' % (mx_s, mn_s, mx, mn, mx - mn)),
        ('Hiệu số lần xuất hiện giữa kí tự nhiều nhất và ít nhất bằng $%d$' % (mx - mn + 2),
         'Sai. Hiệu cần tính là $%d - %d = %d$.' % (mx, mn, mx - mn)),
    )
    s_ab = cnts[0] + cnts[1]
    s_cd = cnts[2] + cnts[3]
    if s_ab > s_cd:
        cmp_true = ('Tổng số lần xuất hiện của $A$ và $B$ lớn hơn tổng số lần xuất hiện của $C$ và $D$',
                    'Đúng. Tổng của $A$ và $B$ là $%d + %d = %d$, lớn hơn tổng của $C$ và $D$ là $%d + %d = %d$.' % (cnts[0], cnts[1], s_ab, cnts[2], cnts[3], s_cd))
        cmp_false = ('Tổng số lần xuất hiện của $A$ và $B$ nhỏ hơn hoặc bằng tổng số lần xuất hiện của $C$ và $D$',
                     'Sai. Tổng của $A$ và $B$ bằng $%d > %d$ (tổng của $C$ và $D$).' % (s_ab, s_cd))
    else:
        cmp_true = ('Tổng số lần xuất hiện của $C$ và $D$ lớn hơn hoặc bằng tổng số lần xuất hiện của $A$ và $B$',
                    'Đúng. Tổng của $C$ và $D$ là $%d + %d = %d \\ge %d$ (tổng của $A$ và $B$).' % (cnts[2], cnts[3], s_cd, s_ab))
        cmp_false = ('Tổng số lần xuất hiện của $A$ và $B$ lớn hơn hẳn tổng số lần xuất hiện của $C$ và $D$',
                     'Sai. Tổng của $A$ và $B$ là $%d \\le %d$ (tổng của $C$ và $D$).' % (s_ab, s_cd))
    p4 = (('\\True ' + cmp_true[0], cmp_true[1]), cmp_false)
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
