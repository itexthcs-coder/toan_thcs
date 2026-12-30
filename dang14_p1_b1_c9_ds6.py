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


def bt_dang14_p1_b1_c9_ds6(self):
    # Bang 3 doi tuong A, B, C va 3 muc Diem 8, Diem 9, Diem 10 (moi dau + ung 1 lan)
    grid = [[random.randint(1, 4) for _ in range(3)] for _ in range(3)]
    marks = [['\\checkmark ' * grid[r][c] for c in range(3)] for r in range(3)]
    ask_type = random.choice(['col', 'row'])
    col_sums = [sum(grid[r][c] for r in range(3)) for c in range(3)]
    row_sums = [sum(grid[r][c] for c in range(3)) for r in range(3)]
    noidungcauhoi = (
        'Bảng thống kê số lần đạt các mức điểm $8, 9, 10$ của ba bạn $A, B, C$ (mỗi dấu $\\checkmark$ ứng với $1$ lần) được cho dưới đây:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|}\n'
        '\\hline\n'
        'Tên & Điểm $8$ & Điểm $9$ & Điểm $10$ \\\\\n'
        '\\hline\n'
        '$A$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '$B$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '$C$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
    ) % (marks[0][0], marks[0][1], marks[0][2], marks[1][0], marks[1][1], marks[1][2], marks[2][0], marks[2][1], marks[2][2])
    if ask_type == 'col':
        c_idx = random.choice([0, 1, 2])
        d_val = [8, 9, 10][c_idx]
        ans = col_sums[c_idx]
        noidungcauhoi += ('Tổng số lần đạt điểm $%d$ của cả ba bạn là bao nhiêu?' % d_val)
        da = '$%d$ lần' % ans
        opts = [k for k in range(2, 14) if k != ans]
        ds = ['$%d$ lần' % o for o in random.sample(opts, 3)]
        loigiai = ('Ở cột Điểm $%d$, số dấu $\\checkmark$ của ba bạn $A, B, C$ lần lượt là $%d, %d, %d$. Tổng số lần là: $%d + %d + %d = %d$.' % (d_val, grid[0][c_idx], grid[1][c_idx], grid[2][c_idx], grid[0][c_idx], grid[1][c_idx], grid[2][c_idx], ans))
    else:
        r_idx = random.choice([0, 1, 2])
        nm = ['A', 'B', 'C'][r_idx]
        ans = row_sums[r_idx]
        noidungcauhoi += ('Tổng số lần đạt điểm $8, 9, 10$ của riêng bạn $%s$ là bao nhiêu?' % nm)
        da = '$%d$ lần' % ans
        opts = [k for k in range(2, 14) if k != ans]
        ds = ['$%d$ lần' % o for o in random.sample(opts, 3)]
        loigiai = ('Ở hàng của bạn $%s$, số dấu $\\checkmark$ ở ba cột lần lượt là $%d, %d, %d$. Tổng cộng là: $%d + %d + %d = %d$.' % (nm, grid[r_idx][0], grid[r_idx][1], grid[r_idx][2], grid[r_idx][0], grid[r_idx][1], grid[r_idx][2], ans))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
