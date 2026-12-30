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


def bt_dang12_p2_b2_c9_ds6(self):
    k = random.choice([4, 5])
    n1, n2, n3, n4 = random.sample(range(2, 6), 4)
    f1, f2, f3, f4_true = n1 * k, n2 * k, n3 * k, n4 * k
    tot = f1 + f2 + f3 + f4_true
    f4_bad = f4_true + random.choice([k, -k if f4_true > k else k])
    if f4_bad == f4_true:
        f4_bad += k
    sum_bad = f1 + f2 + f3 + f4_bad
    noidungcauhoi = (
        'Thực hiện đúng $%d$ phép thử, kết quả thống kê vào bảng dưới đây nhưng riêng ô $D$ bị ghi nhầm số liệu:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Kết quả & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số lần & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Xét tính đúng sai của các khẳng định sau:'
    ) % (tot, f1, f2, f3, f4_bad)
    p1 = (
        ('\\True Bảng trên không hợp lí vì tổng bốn số liệu trong bảng bằng $%d$, khác với $%d$' % (sum_bad, tot),
         'Đúng. Tổng ghi trong bảng là $%d + %d + %d + %d = %d \\neq %d$.' % (f1, f2, f3, f4_bad, sum_bad, tot)),
        ('Bảng thống kê trên hoàn toàn hợp lí với $%d$ phép thử' % tot,
         'Sai. Tổng các số trong bảng là $%d \\neq %d$.' % (sum_bad, tot)),
    )
    p2 = (
        ('\\True Số lần đúng của kết quả $D$ phải là $%d$' % f4_true,
         'Đúng. Số lần của $D$ bằng $%d - (%d + %d + %d) = %d$.' % (tot, f1, f2, f3, f4_true)),
        ('Số lần đúng của kết quả $D$ phải là $%d$' % (f4_true + 2),
         'Sai. Số lần đúng của $D$ là $%d$.' % f4_true),
    )
    p3 = (
        ('\\True Sau khi sửa đúng ô $D$, nếu vẽ biểu đồ tranh với quy ước mỗi biểu tượng ứng với $%d$ lần thì cả bốn hàng đều vẽ được bằng số tự nhiên các biểu tượng nguyên' % k,
         'Đúng. Vì $%d, %d, %d, %d$ đều chia hết cho $%d$.' % (f1, f2, f3, f4_true, k)),
        ('Sau khi sửa đúng ô $D$, nếu vẽ biểu đồ tranh mỗi biểu tượng ứng với $%d$ lần thì hàng $D$ cần $%d$ biểu tượng' % (k, n4 + 2),
         'Sai. Hàng $D$ cần $%d : %d = %d$ biểu tượng.' % (f4_true, k, n4)),
    )
    tot_icons = n1 + n2 + n3 + n4
    if n1 < n2 + n3 + n4:
        p4_false = ('Với quy ước mỗi biểu tượng ứng với $%d$ lần, hàng $A$ cần nhiều biểu tượng hơn tổng ba hàng còn lại' % k,
                    'Sai. Hàng $A$ có $%d$ biểu tượng, ít hơn tổng ba hàng còn lại ($%d$).' % (n1, n2 + n3 + n4))
    else:
        p4_false = ('Với quy ước mỗi biểu tượng ứng với $%d$ lần, tổng số biểu tượng bằng $%d$' % (k, tot_icons + 3),
                    'Sai. Tổng số biểu tượng đúng là $%d : %d = %d$.' % (tot, k, tot_icons))
    p4 = (
        ('\\True Với quy ước mỗi biểu tượng ứng với $%d$ lần, tổng số biểu tượng đúng của cả bốn kết quả là $%d$' % (k, tot_icons),
         'Đúng. Tổng số biểu tượng là $%d : %d = %d$.' % (tot, k, tot_icons)),
        p4_false,
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
