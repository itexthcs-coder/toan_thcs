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


def bt_dang13_p2_b1_c9_ds6(self):
    tot = random.choice([80, 90, 100])
    a = random.choice([25, 30, 35])
    d = random.choice([6, 8, 10])
    rem = tot - a
    while (rem + d) % 2 != 0:
        d += 1
    b = (rem + d) // 2
    c = rem - b
    noidungcauhoi = (
        'Đọc bản tổng hợp số liệu sau: "Trong tổng số $%d$ đối tượng được thống kê chia thành ba nhóm $I, II, III$: nhóm $I$ có $%d$ đối tượng; nhóm $II$ nhiều hơn nhóm $III$ là $%d$ đối tượng."\\\\\n'
        'Xét các khẳng định sau khi lập bảng thống kê từ bản tổng hợp trên:'
    ) % (tot, a, d)
    p1 = (
        ('\\True Tổng số đối tượng của nhóm $II$ và nhóm $III$ là $%d$' % rem,
         'Đúng. $%d - %d = %d$.' % (tot, a, rem)),
        ('Tổng số đối tượng của nhóm $II$ và nhóm $III$ là $%d$' % (rem + 4),
         'Sai. Tổng của hai nhóm này là $%d - %d = %d$.' % (tot, a, rem)),
    )
    p2 = (
        ('\\True Nhóm $II$ có $%d$ đối tượng và nhóm $III$ có $%d$ đối tượng' % (b, c),
         'Đúng. Nhóm $II$ là $(%d + %d) : 2 = %d$, nhóm $III$ là $%d - %d = %d$.' % (rem, d, b, rem, b, c)),
        ('Nhóm $III$ có $%d$ đối tượng' % b,
         'Sai. Nhóm $II$ nhiều hơn nhóm $III$ nên nhóm $III$ là $%d$, còn $%d$ là của nhóm $II$.' % (c, b)),
    )
    mx = max(a, b, c)
    mn = min(a, b, c)
    p3 = (
        ('\\True Chênh lệch giữa nhóm nhiều nhất và nhóm ít nhất là $%d$ đối tượng' % (mx - mn),
         'Đúng. Ba nhóm có $%d, %d, %d$ đối tượng, nên hiệu max và min là $%d - %d = %d$.' % (a, b, c, mx, mn, mx - mn)),
        ('Việc trích xuất số liệu từ bản tổng hợp trên thuộc phương pháp làm thí nghiệm',
         'Sai. Việc lấy dữ liệu từ văn bản/bản tin có sẵn thuộc phương pháp thu thập từ nguồn có sẵn.'),
    )
    p4 = (
        ('\\True Cả ba số liệu trong bảng đều là số tự nhiên dương và có tổng bằng $%d$' % tot,
         'Đúng. $%d + %d + %d = %d$.' % (a, b, c, tot)),
        ('Nếu điền nhóm $I, II, III$ lần lượt là $%d, %d, %d$ thì bảng thống kê vẫn hợp lí' % (a, b + 2, c),
         'Sai. Khi đó tổng là $%d \\neq %d$, nên không hợp lí.' % (tot + 2, tot)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
