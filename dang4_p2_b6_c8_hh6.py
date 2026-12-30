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


def bt_dang4_p2_b6_c8_hh6(self):
    g1, g2, g3 = random.sample(['xAy', 'mBn', 'pCq', 'uDv', 'rEt'], 3)
    a = random.choice([30, 35, 40, 45])
    k = random.choice([2, 3])
    b = a * k
    diff = random.choice([15, 20, 25])
    c = b + diff
    if c > 175:
        c = b - diff
    noidungcauhoi = ('Cho ba góc thỏa mãn $\\widehat{%s} = %d^\\circ$, $\\widehat{%s} = %d^\\circ$ và $\\widehat{%s} = %d^\\circ$.' % (g1, a, g2, b, g3, c))
    p1 = (
        ('\\True Số đo góc $\\widehat{%s}$ gấp $%d$ lần số đo góc $\\widehat{%s}$' % (g2, k, g1),
         'Đúng. Vì $\\widehat{%s} : \\widehat{%s} = %d^\\circ : %d^\\circ = %d$.' % (g2, g1, b, a, k)),
        ('Hai góc $\\widehat{%s}$ và $\\widehat{%s}$ có số đo bằng nhau' % (g1, g2),
         'Sai. Vì $%d^\\circ \\neq %d^\\circ$ nên hai góc không bằng nhau.' % (a, b)),
    )
    cmp_txt = ('lớn hơn góc $\\widehat{%s}$ đúng $%d^\\circ$' % (g2, abs(c - b))) if c > b else ('nhỏ hơn góc $\\widehat{%s}$ đúng $%d^\\circ$' % (g2, abs(c - b)))
    wrong_cmp = ('nhỏ hơn góc $\\widehat{%s}$ đúng $%d^\\circ$' % (g2, abs(c - b))) if c > b else ('lớn hơn góc $\\widehat{%s}$ đúng $%d^\\circ$' % (g2, abs(c - b)))
    p2 = (
        ('\\True Góc $\\widehat{%s}$ %s' % (g3, cmp_txt),
         'Đúng. Chênh lệch giữa $\\widehat{%s} = %d^\\circ$ và $\\widehat{%s} = %d^\\circ$ là $|%d^\\circ - %d^\\circ| = %d^\\circ$.' % (g3, c, g2, b, c, b, abs(c - b))),
        ('Góc $\\widehat{%s}$ %s' % (g3, wrong_cmp),
         'Sai. Vì $\\widehat{%s} = %d^\\circ$ còn $\\widehat{%s} = %d^\\circ$.' % (g3, c, g2, b)),
    )
    if b == 90:
        b_desc_t = 'Góc $\\widehat{%s}$ là góc vuông' % g2
        b_lg_t = 'Đúng. Vì $\\widehat{%s} = 90^\\circ$.' % g2
        b_desc_f = 'Góc $\\widehat{%s}$ là góc nhọn' % g2
        b_lg_f = 'Sai. $\\widehat{%s} = 90^\\circ$ là góc vuông, không phải góc nhọn.' % g2
    elif b < 90:
        b_desc_t = 'Góc $\\widehat{%s}$ nhỏ hơn góc vuông' % g2
        b_lg_t = 'Đúng. Vì $\\widehat{%s} = %d^\\circ < 90^\\circ$.' % (g2, b)
        b_desc_f = 'Góc $\\widehat{%s}$ lớn hơn góc vuông' % g2
        b_lg_f = 'Sai. Vì $\\widehat{%s} = %d^\\circ < 90^\\circ$.' % (g2, b)
    else:
        b_desc_t = 'Góc $\\widehat{%s}$ là góc tù' % g2
        b_lg_t = 'Đúng. Vì $90^\\circ < %d^\\circ < 180^\\circ$.' % b
        b_desc_f = 'Góc $\\widehat{%s}$ là góc nhọn' % g2
        b_lg_f = 'Sai. Vì $\\widehat{%s} = %d^\\circ > 90^\\circ$.' % (g2, b)
    p3 = (
        ('\\True Góc $\\widehat{%s}$ là %s' % (g2, b_desc_t.split('là ')[-1]) if 'là ' in b_desc_t else '\\True ' + b_desc_t, b_lg_t),
        (b_desc_f, b_lg_f),
    )
    ordered = sorted([(a, g1), (b, g2), (c, g3)], key=lambda t: t[0])
    p4 = (
        ('\\True Thứ tự tăng dần của ba góc là $\\widehat{%s} < \\widehat{%s} < \\widehat{%s}$' % (ordered[0][1], ordered[1][1], ordered[2][1]),
         'Đúng. Vì $%d^\\circ < %d^\\circ < %d^\\circ$.' % (ordered[0][0], ordered[1][0], ordered[2][0])),
        ('Góc lớn nhất trong ba góc là $\\widehat{%s}$' % ordered[0][1],
         'Sai. $\\widehat{%s} = %d^\\circ$ là góc nhỏ nhất; góc lớn nhất là $\\widehat{%s} = %d^\\circ$.' % (ordered[0][1], ordered[0][0], ordered[2][1], ordered[2][0])),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
