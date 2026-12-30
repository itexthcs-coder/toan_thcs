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


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang20_p1_b1_c9_ds6(self):
    x1, x2, x3, x4 = random.sample(range(5, 25), 4)
    tot = x1 + x2 + x3 + x4
    mx = max(x1, x2, x3, x4)
    mn = min(x1, x2, x3, x4)
    lbs = ['I', 'II', 'III', 'IV']
    mx_lb = lbs[[x1, x2, x3, x4].index(mx)]
    mn_lb = lbs[[x1, x2, x3, x4].index(mn)]
    noidungcauhoi = (
        'Cho bảng thống kê số lượng phần tử của bốn tập hợp kí hiệu I, II, III, IV như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Tập hợp & I & II & III & IV \\\\\n'
        '\\hline\n'
        'Số phần tử & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Khẳng định nào sau đây là \\textbf{đúng}?'
    ) % (x1, x2, x3, x4)
    da = 'Tổng số phần tử của cả bốn tập hợp là $%d$' % tot
    ds = [
        'Tập hợp %s có số phần tử lớn nhất' % mn_lb,
        'Tập hợp %s có số phần tử nhỏ nhất' % mx_lb,
        'Tổng số phần tử của bốn tập hợp bằng $%d$' % (tot + 5),
    ]
    loigiai = ('Ta kiểm tra từng nhận định: tổng số phần tử của cả bốn tập hợp là $%d + %d + %d + %d = %d$; tập hợp %s có nhiều phần tử nhất ($%d$) và tập hợp %s có ít phần tử nhất ($%d$).' % (x1, x2, x3, x4, tot, mx_lb, mx, mn_lb, mn))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
