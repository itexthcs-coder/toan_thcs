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


def bt_dang4_p2_b1_c9_ds6(self):
    c1, c2, c3, c4 = random.sample([2, 3, 4, 5, 6, 7], 4)
    tot = c1 + c2 + c3 + c4
    mx = max(c1, c2, c3, c4)
    mn = min(c1, c2, c3, c4)
    lbs = ['A', 'B', 'C', 'D']
    vals = [c1, c2, c3, c4]
    mx_lb = lbs[vals.index(mx)]
    mn_lb = lbs[vals.index(mn)]
    noidungcauhoi = (
        'Một thí nghiệm phân loại kết quả vào bốn trạng thái $A, B, C, D$ được ghi lại bằng vạch kiểm đếm (mỗi gạch $/$ ứng với $1$ lần xuất hiện) như bảng sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        'Trạng thái $A$ & %s \\\\\n'
        '\\hline\n'
        'Trạng thái $B$ & %s \\\\\n'
        '\\hline\n'
        'Trạng thái $C$ & %s \\\\\n'
        '\\hline\n'
        'Trạng thái $D$ & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % ('/' * c1, '/' * c2, '/' * c3, '/' * c4)
    p1 = (
        ('\\True Tổng số lần thực hiện thí nghiệm ghi trong bảng là $%d$ lần' % tot,
         'Đúng. Số lần từng trạng thái là $%d, %d, %d, %d$; tổng cộng là $%d + %d + %d + %d = %d$ (lần).' % (c1, c2, c3, c4, c1, c2, c3, c4, tot)),
        ('Tổng số lần thực hiện thí nghiệm ghi trong bảng là $%d$ lần' % (tot + 2),
         'Sai. Tổng số gạch ở cả bốn dòng là $%d + %d + %d + %d = %d$.' % (c1, c2, c3, c4, tot)),
    )
    p2 = (
        ('\\True Trạng thái $%s$ xuất hiện nhiều lần nhất ($%d$ lần)' % (mx_lb, mx),
         'Đúng. Trong bốn giá trị $%d, %d, %d, %d$, lớn nhất là $%d$ ứng với trạng thái $%s$.' % (c1, c2, c3, c4, mx, mx_lb)),
        ('Trạng thái $%s$ xuất hiện nhiều lần nhất' % mn_lb,
         'Sai. Trạng thái $%s$ chỉ xuất hiện $%d$ lần (ít nhất); nhiều nhất là $%s$ ($%d$ lần).' % (mn_lb, mn, mx_lb, mx)),
    )
    p3 = (
        ('\\True Chênh lệch số lần xuất hiện giữa trạng thái nhiều nhất và ít nhất là $%d$ lần' % (mx - mn),
         'Đúng. Hiệu số là $%d - %d = %d$ (lần).' % (mx, mn, mx - mn)),
        ('Tổng số lần xuất hiện của hai trạng thái $A$ và $B$ là $%d$ lần' % (c1 + c2 + 1),
         'Sai. Tổng của $A$ và $B$ là $%d + %d = %d$ (lần).' % (c1, c2, c1 + c2)),
    )
    p4 = (
        ('\\True Hai trạng thái $A$ và $C$ có tổng số lần xuất hiện bằng $%d$' % (c1 + c3),
         'Đúng. Trạng thái $A$ có $%d$ lần, $C$ có $%d$ lần nên tổng là $%d$.' % (c1, c3, c1 + c3)),
        ('Nếu bảng báo tổng số thí nghiệm thực hiện là $%d$ lần thì bảng số liệu trên vẫn hợp lí' % (tot + 3),
         'Sai. Tổng số gạch chỉ có $%d$, khác với $%d$, nên sẽ mâu thuẫn.' % (tot, tot + 3)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
