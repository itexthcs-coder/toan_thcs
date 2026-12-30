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
def bt_dang11_p1_b6_c9_ds6(self):
    while True:
        n = random.choice([50, 80, 100])
        base = [random.randint(5, n // 4) for _ in range(5)]
        c6 = n - sum(base)
        cnts = base + [c6]
        if c6 >= 5:
            mode = random.choice([1, 2, 3])
            if mode == 1:
                ev_txt = 'Số chấm xuất hiện là số chẵn'
                idxs = [1, 3, 5]
                desc = 'mặt $2; 4; 6$ chấm'
            elif mode == 2:
                ev_txt = 'Số chấm xuất hiện lớn hơn $2$'
                idxs = [2, 3, 4, 5]
                desc = 'mặt $3; 4; 5; 6$ chấm'
            else:
                ev_txt = 'Số chấm xuất hiện là số nguyên tố'
                idxs = [1, 2, 4]
                desc = 'mặt $2; 3; 5$ chấm'
            k = sum(cnts[j] for j in idxs)
            pct = Decimal(k * 100) / Decimal(n)
            s_pct = format(pct.normalize(), 'f')
            if ('.' not in s_pct or len(s_pct.split('.')[1]) <= 1) and k != n - k and 15 <= float(pct) <= 85:
                break
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|}\n'
        '\\hline\nSố chấm & $1$ & $2$ & $3$ & $4$ & $5$ & $6$ \\\\\n\\hline\nSố lần & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % tuple(cnts)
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
    terms = ' + '.join(str(cnts[j]) for j in idxs)
    noidungcauhoi = 'Một con xúc xắc được gieo $%d$ lần với bảng thống kê số lần xuất hiện từng mặt như sau:\\\\\n%s\nXác suất thực nghiệm của sự kiện “%s” bằng bao nhiêu phần trăm?' % (n, tbl, ev_txt)
    loigiai = 'Số lần xảy ra sự kiện “%s” (ứng với %s) là: $%s = %d$ (lần).\\\\\nXác suất thực nghiệm là $\\dfrac{%d}{%d} = %s\\%%$.' % (ev_txt, desc, terms, k, k, n, pct_str)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
