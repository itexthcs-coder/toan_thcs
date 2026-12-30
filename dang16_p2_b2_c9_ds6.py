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


def bt_dang16_p2_b2_c9_ds6(self):
    ns = random.choice([5, 10])
    nm = random.choice([15, 20])
    nl = random.choice([5, 10, 15])
    while ns == nm or nm == nl:
        nl = random.choice([5, 10])
    raw = ['S'] * ns + ['M'] * nm + ['L'] * nl
    random.shuffle(raw)
    tot = ns + nm + nl
    raw_txt = ', '.join(raw)
    noidungcauhoi = (
        'Một cửa hàng bán quần áo ghi lại cỡ áo ($S$: Nhỏ, $M$: Vừa, $L$: Lớn) của $%d$ chiếc áo bán ra trong tuần như sau:\\\\\n%s.\\\\\n'
        'Cửa hàng dự định lập bảng thống kê và vẽ biểu đồ tranh với quy ước mỗi biểu tượng chiếc áo ứng với $5$ chiếc áo bán ra. '
        'Xét tính đúng sai của các khẳng định sau:'
    ) % (tot, raw_txt)
    p1 = (
        ('\\True Số chiếc áo cỡ $S$ bán được là $%d$ chiếc và cỡ $M$ là $%d$ chiếc' % (ns, nm),
         'Đúng. Kiểm đếm từ dãy dữ liệu thu được: cỡ $S$ có $%d$ chiếc, cỡ $M$ có $%d$ chiếc, cỡ $L$ có $%d$ chiếc.' % (ns, nm, nl)),
        ('Số chiếc áo cỡ $S$ bán được là $%d$ chiếc' % (ns + 2),
         'Sai. Đếm trực tiếp trong dãy chỉ có $%d$ chiếc áo cỡ $S$.' % ns),
    )
    p2 = (
        ('\\True Cỡ áo bán được nhiều nhất trong tuần là cỡ $M$ (nhiều hơn cả cỡ $S$ và cỡ $L$)',
         'Đúng. Cỡ $M$ bán được $%d$ chiếc, nhiều hơn cả cỡ $S$ ($%d$) và cỡ $L$ ($%d$).' % (nm, ns, nl)),
        ('Cỡ áo bán được nhiều nhất trong tuần là cỡ $S$',
         'Sai. Cỡ $M$ ($%d$ chiếc) mới là cỡ bán được nhiều nhất.' % nm),
    )
    p3 = (
        ('\\True Khi vẽ biểu đồ tranh (mỗi biểu tượng ứng với $5$ chiếc áo), hàng cỡ $M$ cần vẽ $%d$ biểu tượng' % (nm // 5),
         'Đúng. Số biểu tượng cần vẽ cho cỡ $M$ là $%d : 5 = %d$.' % (nm, nm // 5)),
        ('Khi vẽ biểu đồ tranh (mỗi biểu tượng ứng với $5$ chiếc áo), hàng cỡ $L$ cần vẽ $%d$ biểu tượng' % (nl // 5 + 2),
         'Sai. Số biểu tượng cho cỡ $L$ là $%d : 5 = %d$.' % (nl, nl // 5)),
    )
    tot_icons = tot // 5
    p4 = (
        ('\\True Tổng số biểu tượng áo trên cả biểu đồ tranh gồm ba hàng $S, M, L$ là $%d$ biểu tượng' % tot_icons,
         'Đúng. Tổng số áo là $%d$, chia cho $5$ được $%d$ biểu tượng.' % (tot, tot_icons)),
        ('Nếu muốn biểu diễn số áo cỡ $L$ bằng biểu đồ tranh mỗi biểu tượng $5$ chiếc thì phải vẽ thêm $1$ nửa biểu tượng',
         'Sai. Vì $%d$ chia hết cho $5$ nên chỉ cần $%d$ biểu tượng nguyên.' % (nl, nl // 5)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
