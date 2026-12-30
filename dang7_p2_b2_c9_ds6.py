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


def bt_dang7_p2_b2_c9_ds6(self):
    k = random.choice([4, 6, 8])
    n1, n2, n4 = random.sample(range(2, 6), 3)
    a, b, d = n1 * k, n2 * k, n4 * k
    q3 = random.randint(2, 4)
    c = q3 * k + (k // 2)
    tot = a + b + c + d
    noidungcauhoi = (
        'Bảng thống kê sau đây cho biết số liệu của bốn nhóm $A, B, C, D$ với tổng số bằng $%d$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số liệu & $%d$ & $%d$ & ? & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Khi biểu diễn bảng trên bằng biểu đồ tranh với quy ước mỗi biểu tượng $\\bullet$ ứng với $%d$ đơn vị (nửa biểu tượng ứng với $%d$ đơn vị), xét tính đúng sai của các khẳng định sau:'
    ) % (tot, a, b, d, k, k // 2)
    p1 = (
        ('\\True Giá trị còn thiếu ở ô dấu ``?\'\' của nhóm $C$ bằng $%d$' % c,
         'Đúng. Giá trị của nhóm $C$ là $%d - (%d + %d + %d) = %d$.' % (tot, a, b, d, c)),
        ('Giá trị còn thiếu ở ô dấu ``?\'\' của nhóm $C$ bằng $%d$' % (c + k),
         'Sai. Giá trị đúng của nhóm $C$ là $%d - (%d + %d + %d) = %d$.' % (tot, a, b, d, c)),
    )
    p2 = (
        ('\\True Nhóm $C$ cần biểu diễn bằng $%d$ biểu tượng nguyên và $1$ nửa biểu tượng' % q3,
         'Đúng. Vì $%d = %d \\cdot %d + %d$ nên cần $%d$ biểu tượng nguyên và $1$ nửa biểu tượng.' % (c, q3, k, k // 2, q3)),
        ('Nhóm $C$ chỉ cần biểu diễn bằng $%d$ biểu tượng nguyên (không có nửa biểu tượng)' % q3,
         'Sai. Nếu chỉ vẽ $%d$ biểu tượng nguyên thì mới được $%d < %d$.' % (q3, q3 * k, c)),
    )
    p3 = (
        ('\\True Hai nhóm $A$ và $B$ lần lượt cần vẽ $%d$ và $%d$ biểu tượng nguyên' % (n1, n2),
         'Đúng. Nhóm $A$ có $%d : %d = %d$ biểu tượng; nhóm $B$ có $%d : %d = %d$ biểu tượng.' % (a, k, n1, b, k, n2)),
        ('Nhóm $D$ cần vẽ $%d$ biểu tượng nguyên' % (n4 + 1),
         'Sai. Nhóm $D$ cần vẽ $%d : %d = %d$ biểu tượng nguyên.' % (d, k, n4)),
    )
    tot_full = n1 + n2 + q3 + n4
    p4 = (
        ('\\True Tổng cộng trên cả biểu đồ tranh có đúng $%d$ biểu tượng nguyên và $1$ nửa biểu tượng' % tot_full,
         'Đúng. Tổng số biểu tượng nguyên là $%d + %d + %d + %d = %d$, cộng thêm $1$ nửa biểu tượng ở nhóm $C$.' % (n1, n2, q3, n4, tot_full)),
        ('Tổng cộng trên cả biểu đồ tranh có $%d$ biểu tượng nguyên' % (tot_full + 1),
         'Sai. Cả biểu đồ có $%d$ biểu tượng nguyên và $1$ nửa biểu tượng.' % tot_full),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
