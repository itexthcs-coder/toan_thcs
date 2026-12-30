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
def bt_dang14_p1_b6_c9_ds6(self):
    # sums 2..12 (11 entries)
    while True:
        n = random.choice([80, 100])
        weights = [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
        cnts = [max(1, round(n * w / 36.0) + random.randint(-1, 1)) for w in weights]
        diff = n - sum(cnts)
        cnts[5] += diff
        if min(cnts) >= 1 and sum(cnts) == n:
            thr = random.choice([6, 7, 8])
            # sum > thr -> sums thr+1 .. 12 -> indices (thr-1)..10
            k = sum(cnts[thr - 1:])
            pct = Decimal(k * 100) / Decimal(n)
            s_pct = format(pct.normalize(), 'f')
            if ('.' not in s_pct or len(s_pct.split('.')[1]) <= 2) and 15 <= float(pct) <= 75:
                break
    pct_str = _fmt_dec(pct)
    da = '$%s\\%%$' % pct_str
    raw_cands = [Decimal(100) - pct, pct + Decimal(5), pct - Decimal(5), pct + Decimal(10), pct - Decimal(10)]
    ds = []
    for v in raw_cands:
        if Decimal(0) <= v <= Decimal(100):
            sv = '$%s\\%%$' % _fmt_dec(v)
            if sv != da and sv not in ds:
                ds.append(sv)
            if len(ds) == 3:
                break
    hdr_s = ' & '.join('$%d$' % s for s in range(2, 13))
    cnt_s = ' & '.join('$%d$' % c for c in cnts)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|c|c|c|c|c|}\n'
        '\\hline\nTổng số chấm & %s \\\\\n\\hline\nSố lần & %s \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (hdr_s, cnt_s)
    terms = ' + '.join(str(x) for x in cnts[thr - 1:])
    noidungcauhoi = 'Gieo đồng thời hai con xúc xắc cân đối $%d$ lần và ghi lại bảng số lần xuất hiện theo tổng số chấm:\\\\\n%s\nXác suất thực nghiệm của sự kiện “Tổng số chấm trên hai con xúc xắc lớn hơn $%d$” là:' % (n, tbl, thr)
    loigiai = 'Số lần tổng số chấm lớn hơn $%d$ (từ tổng $%d$ đến $12$) là:\\\\\n$%s = %d$ (lần).\\\\\nXác suất thực nghiệm cần tìm là $\\dfrac{%d}{%d} = %s\\%%$.' % (thr, thr + 1, terms, k, k, n, pct_str)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
