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


def bt_dang19_p1_b1_c9_ds6(self):
    n_tot = random.choice([40, 50, 60, 80, 100])
    a = random.randint(10, n_tot // 3)
    b = random.randint(8, n_tot // 3)
    c = n_tot - a - b
    while c <= 0 or c == a or c == b:
        a = random.randint(10, n_tot // 3)
        b = random.randint(8, n_tot // 3)
        c = n_tot - a - b
    noidungcauhoi = (
        'Tổng số kết quả thu được trong một cuộc khảo sát chia thành $3$ loại $M, N, P$ là $%d$ kết quả, được ghi lại trong bảng sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        'Loại & Số lượng \\\\\n'
        '\\hline\n'
        'Loại $M$ & $%d$ \\\\\n'
        '\\hline\n'
        'Loại $N$ & $?$ \\\\\n'
        '\\hline\n'
        'Loại $P$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Số thích hợp để thay cho dấu "$?$" trong bảng trên là:'
    ) % (n_tot, a, c)
    da = '$%d$' % b
    opts = [b + 2, b - 2 if b > 2 else b + 4, a + c]
    ds = ['$%d$' % o for o in opts]
    loigiai = ('Vì tổng số lượng của cả ba loại bằng $%d$ nên số lượng của loại $N$ là: $%d - (%d + %d) = %d - %d = %d$.' % (n_tot, n_tot, a, c, n_tot, a + c, b))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
