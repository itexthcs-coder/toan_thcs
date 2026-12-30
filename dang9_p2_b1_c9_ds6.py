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


def bt_dang9_p2_b1_c9_ds6(self):
    pool_vals = [1, 2, 3, 4]
    raw = [random.choice(pool_vals) for _ in range(12)]
    cnts = {v: raw.count(v) for v in pool_vals}
    while min(cnts.values()) == 0:
        raw = [random.choice(pool_vals) for _ in range(12)]
        cnts = {v: raw.count(v) for v in pool_vals}
    raw_txt = '; '.join('$%d$' % x for x in raw)
    noidungcauhoi = ('Một dãy dữ liệu thu thập được qua $12$ lần ghi chép các giá trị thuộc tập $\\{1; 2; 3; 4\\}$ cho kết quả thô như sau:\\\\\n%s' % raw_txt)
    p1 = (
        ('\\True Giá trị $1$ xuất hiện $%d$ lần và giá trị $2$ xuất hiện $%d$ lần' % (cnts[1], cnts[2]),
         'Đúng. Đếm trong dãy thô ta thấy có $%d$ số $1$ và $%d$ số $2$.' % (cnts[1], cnts[2])),
        ('Giá trị $1$ xuất hiện $%d$ lần' % (cnts[1] + 1),
         'Sai. Số $1$ xuất hiện đúng $%d$ lần.' % cnts[1]),
    )
    p2 = (
        ('\\True Tổng số lần xuất hiện của $3$ và $4$ bằng $%d$ lần' % (cnts[3] + cnts[4]),
         'Đúng. Giá trị $3$ xuất hiện $%d$ lần, $4$ xuất hiện $%d$ lần nên tổng là $%d$.' % (cnts[3], cnts[4], cnts[3] + cnts[4])),
        ('Giá trị $3$ và giá trị $4$ có tổng số lần xuất hiện bằng $%d$' % (cnts[3] + cnts[4] + 2),
         'Sai. Tổng số lần của $3$ và $4$ là $%d + %d = %d$.' % (cnts[3], cnts[4], cnts[3] + cnts[4])),
    )
    mx_f = max(cnts.values())
    mx_keys = [k for k, v in cnts.items() if v == mx_f]
    mn_f = min(cnts.values())
    mn_keys = [k for k, v in cnts.items() if v == mn_f]
    p3 = (
        ('\\True Số lần xuất hiện nhiều nhất của một giá trị trong dãy là $%d$ lần' % mx_f,
         'Đúng. Tần số các giá trị $1, 2, 3, 4$ lần lượt là $%d, %d, %d, %d$, cao nhất là $%d$.' % (cnts[1], cnts[2], cnts[3], cnts[4], mx_f)),
        ('Tổng số lần xuất hiện của cả bốn giá trị không bằng $12$',
         'Sai. $%d + %d + %d + %d = 12$.' % (cnts[1], cnts[2], cnts[3], cnts[4])),
    )
    even_cnt = cnts[2] + cnts[4]
    odd_cnt = cnts[1] + cnts[3]
    if even_cnt == odd_cnt:
        p4_t = ('Số lần xuất hiện các số chẵn ($2, 4$) và các số lẻ ($1, 3$) bằng nhau (đều bằng $6$)',
                'Đúng. Có $%d + %d = 6$ số chẵn và $%d + %d = 6$ số lẻ.' % (cnts[2], cnts[4], cnts[1], cnts[3]))
        p4_f = ('Số lần xuất hiện các số chẵn nhiều hơn các số lẻ',
                'Sai. Số chẵn và số lẻ đều có $6$ lần xuất hiện.')
    else:
        rel = 'nhiều hơn' if even_cnt > odd_cnt else 'ít hơn'
        wrel = 'ít hơn' if even_cnt > odd_cnt else 'nhiều hơn'
        p4_t = ('Số lần xuất hiện các số chẵn ($2, 4$) %s các số lẻ ($1, 3$) là $%d$ lần' % (rel, abs(even_cnt - odd_cnt)),
                'Đúng. Số chẵn có $%d$ lần, số lẻ có $%d$ lần.' % (even_cnt, odd_cnt))
        p4_f = ('Số lần xuất hiện các số chẵn ($2, 4$) %s các số lẻ ($1, 3$)' % wrel,
                'Sai. Số chẵn có $%d$ lần còn số lẻ có $%d$ lần.' % (even_cnt, odd_cnt))
    p4 = (('\\True ' + p4_t[0], p4_t[1]), p4_f)
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
