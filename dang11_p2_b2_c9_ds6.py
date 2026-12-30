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


def bt_dang11_p2_b2_c9_ds6(self):
    k = random.choice([2, 3, 4])
    x_val = random.randint(3, 6) * k
    a_val = random.randint(2, 5) * k
    b_val = 2 * x_val
    d_val = x_val + k
    tot = a_val + b_val + x_val + d_val
    noidungcauhoi = (
        'Cho bảng thống kê số lượng của bốn nhóm đối tượng $A, B, C, D$ biết tổng số lượng của cả bốn nhóm bằng $%d$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số lượng & $%d$ & $2x$ & $x$ & $x + %d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Xét tính đúng sai của các khẳng định sau:'
    ) % (tot, a_val, k)
    p1 = (
        ('\\True Tổng số lượng của ba nhóm $B, C, D$ bằng $%d$' % (tot - a_val),
         'Đúng. Tổng ba nhóm $B, C, D$ là $%d - %d = %d$.' % (tot, a_val, tot - a_val)),
        ('Tổng số lượng của ba nhóm $B, C, D$ bằng $%d$' % (tot - a_val + k),
         'Sai. Tổng của $B, C, D$ bằng $%d - %d = %d$.' % (tot, a_val, tot - a_val)),
    )
    p2 = (
        ('\\True Giá trị $x = %d$' % x_val,
         'Đúng. Ta có $2x + x + (x + %d) = %d \\Rightarrow 4x = %d \\Rightarrow x = %d$.' % (k, tot - a_val, tot - a_val - k, x_val)),
        ('Giá trị $x = %d$' % (x_val + 2),
         'Sai. Giải $4x + %d = %d$ cho $x = %d$.' % (k, tot - a_val, x_val)),
    )
    p3 = (
        ('\\True Nhóm có số lượng lớn nhất trong bảng là nhóm $B$ với $%d$ đối tượng' % b_val,
         'Đúng. Số lượng bốn nhóm lần lượt là $A: %d, B: %d, C: %d, D: %d$, nên $B$ lớn nhất.' % (a_val, b_val, x_val, d_val)),
        ('Nhóm $D$ có số lượng nhiều hơn nhóm $B$',
         'Sai. Nhóm $B$ có $%d$, còn nhóm $D$ có $%d < %d$.' % (b_val, d_val, b_val)),
    )
    n_icons_b = b_val // k
    p4 = (
        ('\\True Nếu vẽ biểu đồ tranh với mỗi biểu tượng ứng với $%d$ đối tượng thì hàng $B$ cần vẽ $%d$ biểu tượng nguyên' % (k, n_icons_b),
         'Đúng. Hàng $B$ có $%d : %d = %d$ biểu tượng nguyên.' % (b_val, k, n_icons_b)),
        ('Nếu vẽ biểu đồ tranh với mỗi biểu tượng ứng với $%d$ đối tượng thì hàng $C$ cần vẽ $%d$ biểu tượng nguyên' % (k, x_val // k + 1),
         'Sai. Hàng $C$ cần vẽ $%d : %d = %d$ biểu tượng.' % (x_val, k, x_val // k)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
