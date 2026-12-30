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
def bt_dang1_p2_b6_c9_ds6(self):
    n = random.choice([40, 50, 80, 100])
    k = random.randint(int(0.35 * n), int(0.65 * n))
    bad_val = random.choice(['1,15', '1,2', '-0,15', '108\\%'])
    noidungcauhoi = 'Xét tính đúng sai của các khẳng định sau về xác suất thực nghiệm khi thực hiện một phép thử ngẫu nhiên $%d$ lần:' % n
    pairs = [
        [
            ('\\True Nếu sự kiện $E$ xảy ra $%d$ lần thì xác suất thực nghiệm của $E$ là $\\dfrac{%d}{%d}$' % (k, k, n),
             'Đúng. Theo định nghĩa, xác suất thực nghiệm bằng tỉ số giữa số lần xảy ra ($%d$) và tổng số lần thực hiện ($%d$).' % (k, n)),
            ('Nếu sự kiện $E$ xảy ra $%d$ lần thì xác suất thực nghiệm của $E$ là $\\dfrac{%d}{%d}$' % (k, n, k),
             'Sai. Phải lấy số lần xảy ra chia cho tổng số lần thực hiện, tức là $\\dfrac{%d}{%d}$.' % (k, n)),
        ],
        [
            ('\\True Khả năng xảy ra của mọi sự kiện trong thí nghiệm luôn nằm trong khoảng từ $0$ đến $1$',
             'Đúng. Vì $0 \\le k \\le n$ nên $0 \\le \\dfrac{k}{n} \\le 1$.'),
            ('Giá trị $%s$ có thể là xác suất thực nghiệm của một sự kiện nào đó' % bad_val,
             'Sai. Mọi xác suất thực nghiệm đều phải nằm trong đoạn từ $0$ đến $1$ (tức $0\\%$ đến $100\\%$).'),
        ],
        [
            ('\\True Sự kiện có xác suất thực nghiệm bằng $0$ nghĩa là sự kiện đó chưa xảy ra lần nào trong $%d$ lần thử' % n,
             'Đúng. Vì $\\dfrac{k}{n} = 0 \\Rightarrow k = 0$.'),
            ('Nếu tung một đồng xu cân đối đúng $%d$ lần thì xác suất thực nghiệm ra mặt Sấp bắt buộc phải bằng $\\dfrac{1}{2}$' % n,
             'Sai. Xác suất thực nghiệm phụ thuộc vào kết quả cụ thể của các lần tung nên không nhất thiết đúng bằng $\\dfrac{1}{2}$.'),
        ],
        [
            ('\\True Xác suất thực nghiệm phụ thuộc vào người thực hiện và số lần thực hiện thí nghiệm',
             'Đúng. Khác người thực hiện hoặc khác số lần thử có thể cho các giá trị xác suất thực nghiệm khác nhau.'),
            ('Hai bạn tung cùng một đồng xu với số lần khác nhau thì luôn thu được xác suất thực nghiệm bằng nhau',
             'Sai. Xác suất thực nghiệm có thể thay đổi tùy theo người chơi và số lần thực hiện.'),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
