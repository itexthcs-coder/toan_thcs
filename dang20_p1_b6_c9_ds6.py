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
    assert len(unique_ds) == 3, 'Need 3 distinct distractors, got ' + str(unique_ds)
    opts = ['\\True ' + str(da), str(unique_ds[0]), str(unique_ds[1]), str(unique_ds[2])]
    random.shuffle(opts)
    dapan = '\\choice \n{' + opts[0] + '}\n{' + opts[1] + '}\n{' + opts[2] + '}\n{' + opts[3] + '}\n'
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang20_p1_b6_c9_ds6(self):
    while True:
        n1 = random.choice([40, 50, 80])
        n2 = random.choice([50, 100])
        k1 = random.randint(int(0.3 * n1), int(0.8 * n1))
        k2 = random.randint(int(0.2 * n2), int(0.7 * n2))
        d1 = Decimal(k1) / Decimal(n1)
        d2 = Decimal(k2) / Decimal(n2)
        s1 = format(d1.normalize(), 'f')
        s2 = format(d2.normalize(), 'f')
        if d1 != d2 and ('.' not in s1 or len(s1.split('.')[1]) <= 2) and ('.' not in s2 or len(s2.split('.')[1]) <= 2):
            diff = abs(d1 - d2)
            sd = format(diff.normalize(), 'f')
            if ('.' not in sd or len(sd.split('.')[1]) <= 2) and diff >= Decimal('0.05'):
                break
    diff_s = _fmt_dec(diff)
    d1_s = _fmt_dec(d1)
    d2_s = _fmt_dec(d2)
    da = '$%s$' % diff_s
    raw_cands = [
        d1 + d2,
        diff + Decimal('0.05'),
        diff + Decimal('0.1'),
        diff + Decimal('0.15'),
        abs(diff - Decimal('0.05')),
    ]
    ds = []
    for v in raw_cands:
        sv = '$%s$' % _fmt_dec(v)
        if sv != da and sv not in ds:
            ds.append(sv)
        if len(ds) == 3:
            break
    noidungcauhoi = 'Hai dãy thử nghiệm độc lập cùng khảo sát sự kiện $E$: ở dãy $I$, thực hiện $%d$ lần thì $E$ xảy ra $%d$ lần; ở dãy $II$, thực hiện $%d$ lần thì $E$ xảy ra $%d$ lần. Hiệu giữa xác suất thực nghiệm lớn hơn và xác suất thực nghiệm nhỏ hơn của sự kiện $E$ ở hai dãy bằng bao nhiêu?' % (n1, k1, n2, k2)
    loigiai = 'Xác suất thực nghiệm ở dãy $I$ là $\\dfrac{%d}{%d} = %s$.\\\\\nXác suất thực nghiệm ở dãy $II$ là $\\dfrac{%d}{%d} = %s$.\\\\\nHiệu giữa hai xác suất thực nghiệm là $|%s - %s| = %s$.' % (k1, n1, d1_s, k2, n2, d2_s, d1_s, d2_s, diff_s)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
