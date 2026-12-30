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


def bt_dang16_p1_b2_c9_ds6(self):
    primes_pool = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    comps_pool = [4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22]
    np_cnt = random.randint(3, 6)
    nc_cnt = 10 - np_cnt
    picked = random.sample(primes_pool, np_cnt) + random.sample(comps_pool, nc_cnt)
    random.shuffle(picked)
    ask_prime = random.choice([True, False])
    ans = np_cnt if ask_prime else nc_cnt
    other_cnt = nc_cnt if ask_prime else np_cnt
    lbl = 'Số nguyên tố' if ask_prime else 'Hợp số'
    matched = sorted([v for v in picked if (v in primes_pool) == ask_prime])
    raw_txt = '; '.join('$%d$' % x for x in picked)
    noidungcauhoi = 'Cho tập hợp gồm $10$ số tự nhiên: %s. Khi lập bảng thống kê phân loại các số trên thành hai nhóm ``Số nguyên tố\'\' và ``Hợp số\'\', số lượng ở cột ``%s\'\' là bao nhiêu?' % (raw_txt, lbl)
    da = '$%d$' % ans
    pool = [v for v in [other_cnt if other_cnt != ans else ans + 2, ans + 1, ans - 1, ans + 3] if v > 0 and v != ans]
    ds = ['$%d$' % v for v in pool[:3]]
    loigiai = 'Trong $10$ số đã cho, các số thuộc nhóm ``%s\'\' là: $%s$, gồm $%d$ số.' % (lbl, ', '.join(str(x) for x in matched), ans)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
