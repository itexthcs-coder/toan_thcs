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


def bt_dang15_p1_b1_c9_ds6(self):
    vals = random.sample(range(12, 39), 5)
    labels = ['M_1', 'M_2', 'M_3', 'M_4', 'M_5']
    mx = max(vals)
    mn = min(vals)
    mx_lb = labels[vals.index(mx)]
    mn_lb = labels[vals.index(mn)]
    ask = random.choice(['max', 'min', 'diff'])
    noidungcauhoi = (
        'Bảng số liệu ghi lại giá trị đo của năm mẫu kí hiệu $M_1, M_2, M_3, M_4, M_5$ như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\n'
        'Mẫu & $M_1$ & $M_2$ & $M_3$ & $M_4$ & $M_5$ \\\\\n'
        '\\hline\n'
        'Số liệu & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
    ) % tuple(vals)
    if ask == 'max':
        noidungcauhoi += 'Mẫu nào có số liệu lớn nhất trong bảng trên?'
        da = 'Mẫu $%s$ (với số liệu $%d$)' % (mx_lb, mx)
        other_lbs = [lb for lb in labels if lb != mx_lb]
        ds = ['Mẫu $%s$ (với số liệu $%d$)' % (lb, vals[labels.index(lb)]) for lb in random.sample(other_lbs, 3)]
        loigiai = ('So sánh các số liệu trong bảng, giá trị lớn nhất là $%d$, thuộc về mẫu $%s$.' % (mx, mx_lb))
    elif ask == 'min':
        noidungcauhoi += 'Mẫu nào có số liệu nhỏ nhất trong bảng trên?'
        da = 'Mẫu $%s$ (với số liệu $%d$)' % (mn_lb, mn)
        other_lbs = [lb for lb in labels if lb != mn_lb]
        ds = ['Mẫu $%s$ (với số liệu $%d$)' % (lb, vals[labels.index(lb)]) for lb in random.sample(other_lbs, 3)]
        loigiai = ('So sánh các số liệu trong bảng, giá trị nhỏ nhất là $%d$, thuộc về mẫu $%s$.' % (mn, mn_lb))
    else:
        diff = mx - mn
        noidungcauhoi += 'Chênh lệch giữa số liệu lớn nhất và số liệu nhỏ nhất trong bảng bằng bao nhiêu?'
        da = '$%d$' % diff
        opts = [k for k in range(2, 30) if k != diff]
        ds = ['$%d$' % o for o in random.sample(opts, 3)]
        loigiai = ('Số liệu lớn nhất là $%d$, nhỏ nhất là $%d$, nên chênh lệch là: $%d - %d = %d$.' % (mx, mn, mx, mn, diff))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
