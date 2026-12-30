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


def bt_dang3_p2_b2_c9_ds6(self):
    b1 = random.choice([10, 15, 20])
    b2 = b1 + 10
    b3 = b2 + 10
    raw = random.sample(range(b1, b3 + 15), 12)
    g1 = [v for v in raw if b1 <= v < b2]
    g2 = [v for v in raw if b2 <= v < b3]
    g3 = [v for v in raw if v >= b3]
    while min(len(g1), len(g2), len(g3)) < 2:
        raw = random.sample(range(b1, b3 + 15), 12)
        g1 = [v for v in raw if b1 <= v < b2]
        g2 = [v for v in raw if b2 <= v < b3]
        g3 = [v for v in raw if v >= b3]
    n1, n2, n3 = len(g1), len(g2), len(g3)
    raw_txt = '; '.join('$%d$' % v for v in raw)
    noidungcauhoi = (
        'Cho dãy gồm $12$ số tự nhiên:\\\\\n%s.\\\\\n'
        'Phân loại các số trên vào bảng thống kê theo ba nhóm: Nhóm $1$ (từ $%d$ đến dưới $%d$), Nhóm $2$ (từ $%d$ đến dưới $%d$), Nhóm $3$ (từ $%d$ trở lên). '
        'Xét tính đúng sai của các nhận định sau:'
    ) % (raw_txt, b1, b2, b2, b3, b3)
    p1 = (
        ('\\True Nhóm $1$ có đúng $%d$ số' % n1,
         'Đúng. Các số từ $%d$ đến dưới $%d$ gồm $%s$ ($%d$ số).' % (b1, b2, ', '.join(str(x) for x in g1), n1)),
        ('Nhóm $1$ có đúng $%d$ số' % (n1 + 1),
         'Sai. Chỉ có $%d$ số thuộc Nhóm $1$ là $%s$.' % (n1, ', '.join(str(x) for x in g1))),
    )
    p2 = (
        ('\\True Nhóm $2$ có đúng $%d$ số' % n2,
         'Đúng. Các số từ $%d$ đến dưới $%d$ gồm $%s$ ($%d$ số).' % (b2, b3, ', '.join(str(x) for x in g2), n2)),
        ('Nhóm $2$ có đúng $%d$ số' % (n2 - 1),
         'Sai. Nhóm $2$ có $%d$ số là $%s$.' % (n2, ', '.join(str(x) for x in g2))),
    )
    p3 = (
        ('\\True Tổng số lượng phần tử thuộc Nhóm $2$ và Nhóm $3$ bằng $%d$' % (n2 + n3),
         'Đúng. Số phần tử thuộc Nhóm $2$ và Nhóm $3$ (từ $%d$ trở lên) là $%d + %d = %d$.' % (b2, n2, n3, n2 + n3)),
        ('Tổng số lượng phần tử thuộc Nhóm $2$ và Nhóm $3$ bằng $%d$' % (n2 + n3 - 1),
         'Sai. Tổng số lượng của Nhóm $2$ và Nhóm $3$ là $%d + %d = %d$.' % (n2, n3, n2 + n3)),
    )
    cnts = [n1, n2, n3]
    mx_n = max(cnts)
    mx_grps = [i + 1 for i, c in enumerate(cnts) if c == mx_n]
    if len(mx_grps) == 1:
        g_best = mx_grps[0]
        g_other = (g_best % 3) + 1
        p4 = (
            ('\\True Nhóm $%d$ có nhiều phần tử nhất trong ba nhóm' % g_best,
             'Đúng. Số phần tử của ba nhóm lần lượt là $%d, %d, %d$, nên Nhóm $%d$ nhiều nhất.' % (n1, n2, n3, g_best)),
            ('Nhóm $%d$ có nhiều phần tử nhất trong ba nhóm' % g_other,
             'Sai. Số phần tử của ba nhóm lần lượt là $%d, %d, %d$, nên Nhóm $%d$ mới có nhiều phần tử nhất.' % (n1, n2, n3, g_best)),
        )
    else:
        p4 = (
            ('\\True Có ít nhất hai nhóm có số lượng phần tử bằng nhau và bằng $%d$' % mx_n,
             'Đúng. Số phần tử của ba nhóm lần lượt là $%d, %d, %d$.' % (n1, n2, n3)),
            ('Cả ba nhóm có số lượng phần tử đôi một khác nhau',
             'Sai. Trong ba số $%d, %d, %d$ có hai nhóm bằng nhau là $%d$.' % (n1, n2, n3, mx_n)),
        )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
