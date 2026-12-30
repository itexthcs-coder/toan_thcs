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
def bt_dang3_p2_b6_c9_ds6(self):
    while True:
        n1 = random.choice([40, 50, 60])
        n2 = random.choice([80, 100, 120])
        k1 = random.randint(int(0.35 * n1), int(0.75 * n1))
        k2 = random.randint(int(0.35 * n2), int(0.75 * n2))
        f1 = Fraction(k1, n1)
        f2 = Fraction(k2, n2)
        f_pool = Fraction(k1 + k2, n1 + n2)
        if f1 != f2 and n1 + n2 <= 200:
            break
    hi_name = 'An' if f1 > f2 else 'Bình'
    lo_name = 'Bình' if f1 > f2 else 'An'
    s_f1 = '\\dfrac{%d}{%d}' % (f1.numerator, f1.denominator)
    s_f2 = '\\dfrac{%d}{%d}' % (f2.numerator, f2.denominator)
    s_fp = '\\dfrac{%d}{%d}' % (f_pool.numerator, f_pool.denominator)
    noidungcauhoi = (
        'An tung một đồng xu $%d$ lần thì có $%d$ lần xuất hiện mặt Ngửa. '
        'Bình tung đồng xu đó $%d$ lần thì có $%d$ lần xuất hiện mặt Ngửa. Xét tính đúng sai của các khẳng định sau:'
    ) % (n1, k1, n2, k2)
    pairs = [
        [
            ('\\True Xác suất thực nghiệm xuất hiện mặt Ngửa trong thí nghiệm của An là $%s$' % s_f1,
             'Đúng. An được $\\dfrac{%d}{%d} = %s$.' % (k1, n1, s_f1)),
            ('Xác suất thực nghiệm xuất hiện mặt Ngửa trong thí nghiệm của An là $\\dfrac{%d}{%d}$' % (n1 - k1, n1),
             'Sai. Đó là xác suất mặt Sấp; mặt Ngửa của An là $%s$.' % s_f1),
        ],
        [
            ('\\True Trong lần thử của mình, xác suất thực nghiệm của %s lớn hơn của %s' % (hi_name, lo_name),
             'Đúng. So sánh $%s$ và $%s$ ta thấy %s lớn hơn %s.' % (s_f1, s_f2, hi_name, lo_name)),
            ('Trong lần thử của mình, xác suất thực nghiệm của %s lớn hơn của %s' % (lo_name, hi_name),
             'Sai. So sánh thấy xác suất thực nghiệm của %s lớn hơn.' % hi_name),
        ],
        [
            ('\\True Nếu gộp cả hai lần thử của An và Bình ($%d$ lần tung) thì xác suất thực nghiệm mặt Ngửa là $%s$' % (n1 + n2, s_fp),
             'Đúng. Tổng cộng $%d + %d = %d$ lần tung có $%d + %d = %d$ lần Ngửa, tỉ số là $\\dfrac{%d}{%d} = %s$.' % (n1, n2, n1 + n2, k1, k2, k1 + k2, k1 + k2, n1 + n2, s_fp)),
            ('Nếu gộp cả hai lần thử thì xác suất thực nghiệm mặt Ngửa là $%s + %s$' % (s_f1, s_f2),
             'Sai. Không được cộng hai xác suất; phải lấy tổng số lần Ngửa chia cho tổng số lần tung: $\\dfrac{%d}{%d} = %s$.' % (k1 + k2, n1 + n2, s_fp)),
        ],
        [
            ('\\True Dù tỉ số của An và Bình khác nhau nhưng cả hai đều tính đúng xác suất thực nghiệm cho thí nghiệm của mình',
             'Đúng. Xác suất thực nghiệm phụ thuộc vào người thực hiện và số lần thực hiện.'),
            ('Vì An và Bình tung cùng một đồng xu nên chỉ bạn nào tung nhiều lần hơn mới tính đúng xác suất thực nghiệm',
             'Sai. Mỗi phép thử độc lập cho một giá trị xác suất thực nghiệm hợp lệ riêng.'),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
