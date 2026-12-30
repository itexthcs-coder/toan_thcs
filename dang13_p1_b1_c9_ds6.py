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


def bt_dang13_p1_b1_c9_ds6(self):
    c1 = random.randint(4, 8)
    c2 = random.randint(2, 6)
    c3 = random.randint(1, 5)
    while len({c1, c2, c3}) < 3:
        c2 = random.randint(2, 7)
        c3 = random.randint(1, 5)
    tot = c1 + c2 + c3
    max_c = max(c1, c2, c3)
    min_c = min(c1, c2, c3)
    ask = random.choice(['tot', 'diff'])
    noidungcauhoi = (
        'Bảng ghi chép kết quả phân loại $3$ nhóm đối tượng $X, Y, Z$ bằng vạch kiểm đếm (mỗi gạch $/$ ứng với $1$ đối tượng) như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        'Nhóm $X$ & %s \\\\\n'
        '\\hline\n'
        'Nhóm $Y$ & %s \\\\\n'
        '\\hline\n'
        'Nhóm $Z$ & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
    ) % ('/' * c1, '/' * c2, '/' * c3)
    if ask == 'tot':
        noidungcauhoi += 'Tổng số đối tượng được thống kê trong cả ba nhóm là bao nhiêu?'
        da = '$%d$ đối tượng' % tot
        opts = [tot - 1, tot + 1, tot + 2]
        ds = ['$%d$ đối tượng' % o for o in opts]
        loigiai = ('Đếm số vạch ở từng nhóm: nhóm $X$ có $%d$, nhóm $Y$ có $%d$, nhóm $Z$ có $%d$. Tổng số đối tượng là: $%d + %d + %d = %d$.' % (c1, c2, c3, c1, c2, c3, tot))
    else:
        diff = max_c - min_c
        noidungcauhoi += 'Nhóm nhiều nhất hơn nhóm ít nhất bao nhiêu đối tượng?'
        da = '$%d$ đối tượng' % diff
        opts = [k for k in range(1, 8) if k != diff]
        ds = ['$%d$ đối tượng' % o for o in random.sample(opts, 3)]
        loigiai = ('Số lượng các nhóm lần lượt là $%d, %d, %d$. Nhóm nhiều nhất là $%d$, nhóm ít nhất là $%d$, nên chênh lệch là $%d - %d = %d$ đối tượng.' % (c1, c2, c3, max_c, min_c, max_c, min_c, diff))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
