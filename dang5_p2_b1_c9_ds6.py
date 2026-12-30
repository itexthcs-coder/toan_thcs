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


def bt_dang5_p2_b1_c9_ds6(self):
    g = [[random.randint(1, 3) for _ in range(3)] for _ in range(3)]
    while len({sum(g[0]), sum(g[1]), sum(g[2])}) < 3:
        g = [[random.randint(1, 4) for _ in range(3)] for _ in range(3)]
    r_sums = [sum(g[i]) for i in range(3)]
    c_sums = [sum(g[r][c] for r in range(3)) for c in range(3)]
    tot = sum(r_sums)
    mx_r = max(r_sums)
    mn_r = min(r_sums)
    names = ['X', 'Y', 'Z']
    mx_nm = names[r_sums.index(mx_r)]
    mn_nm = names[r_sums.index(mn_r)]
    marks = [['\\checkmark ' * g[r][c] for c in range(3)] for r in range(3)]
    noidungcauhoi = (
        'Bảng thống kê số lần đạt ba mức điểm $8, 9, 10$ của ba nhóm $X, Y, Z$ (mỗi dấu $\\checkmark$ ứng với $1$ lần) được ghi như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & Điểm $8$ & Điểm $9$ & Điểm $10$ \\\\\n'
        '\\hline\n'
        '$X$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '$Y$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '$Z$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (marks[0][0], marks[0][1], marks[0][2], marks[1][0], marks[1][1], marks[1][2], marks[2][0], marks[2][1], marks[2][2])
    p1 = (
        ('\\True Tổng số lần đạt điểm $8$ của cả ba nhóm là $%d$ lần' % c_sums[0],
         'Đúng. Ở cột Điểm $8$ có $%d + %d + %d = %d$ dấu $\\checkmark$.' % (g[0][0], g[1][0], g[2][0], c_sums[0])),
        ('Tổng số lần đạt điểm $8$ của cả ba nhóm là $%d$ lần' % (c_sums[0] + 1),
         'Sai. Ở cột Điểm $8$ có đúng $%d$ dấu $\\checkmark$.' % c_sums[0]),
    )
    p2 = (
        ('\\True Nhóm $%s$ có tổng số lượt đạt điểm cao nhất ($%d$ lượt)' % (mx_nm, mx_r),
         'Đúng. Tổng số dấu $\\checkmark$ của ba nhóm $X, Y, Z$ lần lượt là $%d, %d, %d$, nên cao nhất là $%s$ ($%d$).' % (r_sums[0], r_sums[1], r_sums[2], mx_nm, mx_r)),
        ('Nhóm $%s$ có tổng số lượt đạt điểm cao nhất' % mn_nm,
         'Sai. Nhóm $%s$ có ít lượt nhất ($%d$), cao nhất là nhóm $%s$ ($%d$).' % (mn_nm, mn_r, mx_nm, mx_r)),
    )
    p3 = (
        ('\\True Tổng số lượt ghi nhận trong cả bảng là $%d$ lượt' % tot,
         'Đúng. Tổng cộng là $%d + %d + %d = %d$ (lượt).' % (r_sums[0], r_sums[1], r_sums[2], tot)),
        ('Cột Điểm $10$ có tổng số lượt là $%d$' % (c_sums[2] + 2),
         'Sai. Ở cột Điểm $10$ có $%d + %d + %d = %d$ lượt.' % (g[0][2], g[1][2], g[2][2], c_sums[2])),
    )
    if c_sums[0] == c_sums[2]:
        p4_t = ('Tổng số lần đạt điểm $8$ và điểm $10$ của cả ba nhóm bằng nhau (đều bằng $%d$)' % c_sums[0],
                'Đúng. Cả hai cột đều có $%d$ lượt.' % c_sums[0])
        p4_f = ('Cột Điểm $8$ nhiều hơn cột Điểm $10$ là $2$ lượt',
                'Sai. Hai cột có số lượt bằng nhau ($%d$).' % c_sums[0])
    else:
        rel = 'nhiều hơn' if c_sums[0] > c_sums[2] else 'ít hơn'
        wrel = 'ít hơn' if c_sums[0] > c_sums[2] else 'nhiều hơn'
        p4_t = ('Số lượt đạt điểm $8$ %s số lượt đạt điểm $10$ đúng $%d$ lượt' % (rel, abs(c_sums[0] - c_sums[2])),
                'Đúng. Vì điểm $8$ có $%d$ lượt còn điểm $10$ có $%d$ lượt.' % (c_sums[0], c_sums[2]))
        p4_f = ('Số lượt đạt điểm $8$ %s số lượt đạt điểm $10$' % wrel,
                'Sai. Điểm $8$ có $%d$ lượt còn điểm $10$ có $%d$ lượt.' % (c_sums[0], c_sums[2]))
    p4 = (('\\True ' + p4_t[0], p4_t[1]), p4_f)
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
