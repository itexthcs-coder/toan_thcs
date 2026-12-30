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


def bt_dang3_p1_b2_c9_ds6(self):
    syms = random.choice([('A', 'B', 'C'), ('X', 'Y', 'Z'), ('P', 'Q', 'R')])
    c1, c2, c3 = syms
    n1 = random.randint(4, 7)
    n2 = random.randint(3, 6)
    n3 = random.randint(3, 6)
    while len({n1, n2, n3}) < 3:
        n2 = random.randint(3, 7)
        n3 = random.randint(2, 7)
    raw = [c1] * n1 + [c2] * n2 + [c3] * n3
    random.shuffle(raw)
    raw_txt = ', '.join('$%s$' % ch for ch in raw)
    target = random.choice([0, 1, 2])
    counts = [n1, n2, n3]
    lbls = [c1, c2, c3]
    ans = counts[target]
    tot = n1 + n2 + n3
    q_cells = ['?' if i == target else '$%d$' % counts[i] for i in range(3)]
    noidungcauhoi = (
        'Cho dãy dữ liệu gồm $%d$ kí tự sau đây:\\\\\n%s.\\\\\n'
        'Bảng thống kê số lần xuất hiện của từng kí tự được lập như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\n'
        'Kí tự & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        'Số lần & %s & %s & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Giá trị cần điền vào dấu ``?\'\' ứng với kí tự $%s$ là bao nhiêu?'
    ) % (tot, raw_txt, c1, c2, c3, q_cells[0], q_cells[1], q_cells[2], lbls[target])
    da = '$%d$' % ans
    pool = [v for v in [ans - 1, ans + 1, ans + 2, tot - ans] if v > 0 and v != ans]
    ds = ['$%d$' % v for v in pool[:3]]
    loigiai = 'Đếm trực tiếp trong dãy gồm $%d$ kí tự đã cho, ta thấy kí tự $%s$ xuất hiện đúng $%d$ lần. Vậy số cần điền vào dấu ``?\'\' là $%d$.' % (tot, lbls[target], ans, ans)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
