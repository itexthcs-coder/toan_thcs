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
def bt_dang10_p2_b6_c9_ds6(self):
    while True:
        seq = [random.choice(['S', 'N']) for _ in range(20)]
        first10 = seq[:10]
        last10 = seq[10:]
        n_all = seq.count('N')
        n_f10 = first10.count('N')
        s_l10 = last10.count('S')
        n_l10 = last10.count('N')
        if n_f10 != n_l10 and 6 <= n_all <= 14:
            break
    pct_all = n_all * 5
    f10_dec = _fmt_dec(Decimal(n_f10) / Decimal(10))
    l10_s_dec = _fmt_dec(Decimal(s_l10) / Decimal(10))
    l10_n_dec = _fmt_dec(Decimal(n_l10) / Decimal(10))
    hi_part = '$10$ lần đầu' if n_f10 > n_l10 else '$10$ lần cuối'
    lo_part = '$10$ lần cuối' if n_f10 > n_l10 else '$10$ lần đầu'
    noidungcauhoi = (
        'Tung một đồng xu cân đối liên tiếp $20$ lần ($S$: sấp, $N$: ngửa) và ghi lại dãy kết quả theo thứ tự:\\\\\n'
        '\\centerline{\\texttt{%s}}\n'
        'Xét tính đúng sai của các khẳng định sau:'
    ) % (' '.join(seq))
    pairs = [
        [
            ('\\True Trong cả $20$ lần tung, xác suất thực nghiệm xuất hiện mặt Ngửa ($N$) là $%d\\%%$' % pct_all,
             'Đúng. Đếm được $%d$ lần ra $N$ trong $20$ lần tung, nên $\\dfrac{%d}{20} = %d\\%%$.' % (n_all, n_all, pct_all)),
            ('Trong cả $20$ lần tung, xác suất thực nghiệm xuất hiện mặt Ngửa ($N$) là $%d\\%%$' % (100 - pct_all),
             'Sai. $%d\\%%$ là xác suất mặt Sấp; mặt Ngửa là $%d\\%%$.' % (100 - pct_all, pct_all)),
        ],
        [
            ('\\True Xét riêng $10$ lần tung đầu tiên, xác suất thực nghiệm ra mặt $N$ là $%s$' % f10_dec,
             'Đúng. Trong $10$ lần đầu có $%d$ lần ra $N$, xác suất là $\\dfrac{%d}{10} = %s$.' % (n_f10, n_f10, f10_dec)),
            ('Xét riêng $10$ lần tung đầu tiên, xác suất thực nghiệm ra mặt $N$ là $%s$' % _fmt_dec(Decimal(10 - n_f10) / Decimal(10)),
             'Sai. Đếm được $%d$ lần $N$ trong $10$ lần đầu nên xác suất là $%s$.' % (n_f10, f10_dec)),
        ],
        [
            ('\\True Xét riêng $10$ lần tung cuối cùng, xác suất thực nghiệm ra mặt Sấp ($S$) là $%s$' % l10_s_dec,
             'Đúng. Trong $10$ lần cuối có $%d$ lần ra $S$, xác suất là $\\dfrac{%d}{10} = %s$.' % (s_l10, s_l10, l10_s_dec)),
            ('Xét riêng $10$ lần tung cuối cùng, xác suất thực nghiệm ra mặt Sấp ($S$) là $%s$' % l10_n_dec,
             'Sai. Trong $10$ lần cuối có $%d$ lần $S$ nên xác suất ra $S$ là $%s$.' % (s_l10, l10_s_dec)),
        ],
        [
            ('\\True Xác suất thực nghiệm mặt $N$ trong %s lớn hơn trong %s' % (hi_part, lo_part),
             'Đúng. So sánh $%s$ và $%s$ thấy %s lớn hơn.' % (f10_dec, l10_n_dec, hi_part)),
            ('Xác suất thực nghiệm mặt $N$ trong $10$ lần đầu và $10$ lần cuối bằng nhau',
             'Sai. Số lần ra $N$ ở hai nửa là $%d$ và $%d$ (khác nhau).' % (n_f10, n_l10)),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
