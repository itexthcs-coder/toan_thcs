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


def bt_dang20_p1_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'A'])
    k = random.choice([3, 4])
    m = random.choice([1, 2, 3])
    old_cnt = k * (k - 1) // 2
    new_n = k + m
    new_cnt = new_n * (new_n - 1) // 2
    diff = new_cnt - old_cnt
    noidungcauhoi = ('Cho $%d$ tia phân biệt chung gốc $%s$ không có hai tia nào đối nhau. Nếu vẽ thêm $%d$ tia phân biệt chung gốc $%s$ nữa (sao cho trong tất cả các tia vẫn không có hai tia nào đối nhau) thì số góc đỉnh $%s$ tăng thêm bao nhiêu góc?' % (k, v, m, v, v))
    da = '$%d$ góc' % diff
    cands = [m, m * (m - 1) // 2, new_cnt, diff + 1, diff - 1]
    ds = []
    for c in cands:
        s_c = '$%d$ góc' % c
        if c != diff and c > 0 and s_c not in ds:
            ds.append(s_c)
            if len(ds) == 3:
                break
    loigiai = ('Ban đầu $%d$ tia chung gốc tạo thành $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\nSau khi vẽ thêm $%d$ tia, tổng số tia chung gốc là $%d + %d = %d$ (tia), tạo thành $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\nVậy số góc đỉnh $%s$ tăng thêm là: $%d - %d = %d$ (góc).' % (k, k, k - 1, old_cnt, m, k, m, new_n, new_n, new_n - 1, new_cnt, v, new_cnt, old_cnt, diff))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
