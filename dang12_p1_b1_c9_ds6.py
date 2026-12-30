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


def bt_dang12_p1_b1_c9_ds6(self):
    n_tot = random.choice([30, 32, 35, 36, 40])
    c0 = random.randint(10, 16)
    c1 = random.randint(8, 12)
    c2 = random.randint(3, 6)
    c3 = n_tot - (c0 + c1 + c2)
    while c3 <= 0:
        c0 -= 1
        c3 = n_tot - (c0 + c1 + c2)
    delta = random.choice([1, 2, -1, -2])
    c3_bad = max(1, c3 + delta)
    if c3_bad == c3:
        c3_bad = c3 + 1
    actual_sum = c0 + c1 + c2 + c3_bad
    noidungcauhoi = (
        'Bảng sau thống kê số lần xuất hiện các giá trị $0, 1, 2, 3$ qua đúng $%d$ lần quan sát:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Giá trị & $0$ & $1$ & $2$ & $3$ \\\\\n'
        '\\hline\n'
        'Số lần xuất hiện & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Điểm \\textbf{không hợp lí} trong bảng thống kê trên là gì?'
    ) % (n_tot, c0, c1, c2, c3_bad)
    da = 'Tổng số lần xuất hiện trong bảng là $%d$, khác với $%d$ lần quan sát' % (actual_sum, n_tot)
    ds = [
        'Giá trị $0$ xuất hiện nhiều hơn giá trị $1$',
        'Bảng có $4$ cột giá trị là quá nhiều',
        'Có giá trị không xuất hiện lần nào',
    ]
    loigiai = ('Tổng số lần xuất hiện ghi trong bảng là: $%d + %d + %d + %d = %d$. Vì tổng số lần quan sát ban đầu là $%d \\neq %d$ nên bảng số liệu chưa hợp lí.' % (c0, c1, c2, c3_bad, actual_sum, n_tot, actual_sum))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
