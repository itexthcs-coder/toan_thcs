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
def bt_dang17_p2_b6_c9_ds6(self):
    while True:
        n1 = random.choice([30, 40, 50])
        n2 = random.choice([40, 50, 60])
        k1 = random.randint(int(0.65 * n1), n1 - 3)
        k2 = random.randint(int(0.65 * n2), n2 - 3)
        p1 = Decimal(k1 * 100) / Decimal(n1)
        p2 = Decimal(k2 * 100) / Decimal(n2)
        s1 = format(p1.normalize(), 'f')
        s2 = format(p2.normalize(), 'f')
        if p1 != p2 and ('.' not in s1 or len(s1.split('.')[1]) <= 1) and ('.' not in s2 or len(s2.split('.')[1]) <= 1):
            fp = Fraction(k1 + k2, n1 + n2)
            break
    p1_s = _fmt_dec(p1)
    p2_s = _fmt_dec(p2)
    fail1_s = _fmt_dec(Decimal(100) - p1)
    hi_cls = '6A' if p1 > p2 else '6B'
    lo_cls = '6B' if p1 > p2 else '6A'
    s_fp = '\\dfrac{%d}{%d}' % (fp.numerator, fp.denominator)
    noidungcauhoi = (
        'Trong buổi thực hành môn Khoa học tự nhiên đo thể tích vật thể không xác định được hình dạng: '
        'lớp 6A có $%d$ học sinh thực hiện phép đo thì có $%d$ học sinh thực hiện thành công; '
        'lớp 6B có $%d$ học sinh thực hiện thì có $%d$ học sinh thực hiện thành công. Xét tính đúng sai của các khẳng định sau:'
    ) % (n1, k1, n2, k2)
    pairs = [
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Phép đo thành công” ở lớp 6A là $%s\\%%$' % p1_s,
             'Đúng. $\\dfrac{%d}{%d} = %s\\%%$.' % (k1, n1, p1_s)),
            ('Xác suất thực nghiệm của sự kiện “Phép đo thành công” ở lớp 6A là $%s\\%%$' % _fmt_dec(p1 - Decimal(5)),
             'Sai. Tính đúng: $\\dfrac{%d}{%d} = %s\\%%$.' % (k1, n1, p1_s)),
        ],
        [
            ('\\True Ở lớp 6A, xác suất thực nghiệm của sự kiện “Phép đo chưa thành công” là $%s\\%%$' % fail1_s,
             'Đúng. Có $%d - %d = %d$ bạn chưa thành công, chiếm $\\dfrac{%d}{%d} = %s\\%%$.' % (n1, k1, n1 - k1, n1 - k1, n1, fail1_s)),
            ('Ở lớp 6A, xác suất thực nghiệm của sự kiện “Phép đo chưa thành công” là $%s\\%%$' % p1_s,
             'Sai. $%s\\%%$ là tỉ lệ thành công; chưa thành công là $100\\%% - %s\\%% = %s\\%%$.' % (p1_s, p1_s, fail1_s)),
        ],
        [
            ('\\True Xác suất thực nghiệm đo thành công ở lớp %s ($%s\\%%$) cao hơn lớp %s ($%s\\%%$)' % (hi_cls, p1_s if p1 > p2 else p2_s, lo_cls, p2_s if p1 > p2 else p1_s),
             'Đúng. So sánh $%s\\%%$ (6A) và $%s\\%%$ (6B) thấy lớp %s cao hơn.' % (p1_s, p2_s, hi_cls)),
            ('Xác suất thực nghiệm đo thành công ở lớp %s cao hơn lớp %s' % (lo_cls, hi_cls),
             'Sai. Thực tế lớp %s đạt xác suất cao hơn.' % hi_cls),
        ],
        [
            ('\\True Tính chung cả hai lớp ($%d$ học sinh), xác suất thực nghiệm thành công là $%s$' % (n1 + n2, s_fp),
             'Đúng. $\\dfrac{%d + %d}{%d + %d} = \\dfrac{%d}{%d} = %s$.' % (k1, k2, n1, n2, k1 + k2, n1 + n2, s_fp)),
            ('Nếu toàn bộ $%d$ học sinh lớp 6A đều đo thành công thì xác suất thực nghiệm của lớp 6A là $0,9$' % n1,
             'Sai. Khi cả $%d$ học sinh thành công thì xác suất thực nghiệm bằng $\\dfrac{%d}{%d} = 1$ (hay $100\\%%$).' % (n1, n1, n1)),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
