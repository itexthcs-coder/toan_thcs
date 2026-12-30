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
def bt_dang15_p1_b6_c9_ds6(self):
    while True:
        n = random.choice([16, 20])
        rolls = [random.randint(1, 6) for _ in range(n)]
        mode = random.choice([1, 2])
        if mode == 1:
            cond_txt = 'Số chấm chia hết cho $3$'
            k = sum(1 for r in rolls if r % 3 == 0)
            desc = 'các mặt $3; 6$ chấm'
        else:
            cond_txt = 'Số chấm không nhỏ hơn $4$'
            k = sum(1 for r in rolls if r >= 4)
            desc = 'các mặt $4; 5; 6$ chấm'
        dec = Decimal(k) / Decimal(n)
        s_dec = format(dec.normalize(), 'f')
        if 3 <= k <= n - 3 and k != n - k and ('.' not in s_dec or len(s_dec.split('.')[1]) <= 2):
            break
    da_val = _fmt_dec(dec)
    da = '$%s$' % da_val
    raw_cands = [Decimal(1) - dec, dec + Decimal('0.1'), dec - Decimal('0.1'), dec + Decimal('0.05'), dec - Decimal('0.05'), dec + Decimal('0.15')]
    ds = []
    for v in raw_cands:
        if Decimal(0) <= v <= Decimal(1):
            sv = '$%s$' % _fmt_dec(v)
            if sv != da and sv not in ds:
                ds.append(sv)
            if len(ds) == 3:
                break
    noidungcauhoi = 'Gieo một con xúc xắc cân đối $%d$ lần liên tiếp, thu được dãy kết quả:\\\\\n$%s$.\\\\\nXác suất thực nghiệm (viết dưới dạng số thập phân) của sự kiện “%s” là:' % (n, '; '.join(str(r) for r in rolls), cond_txt)
    loigiai = 'Đếm trong dãy $%d$ kết quả có $%d$ lần xuất hiện %s.\\\\\nXác suất thực nghiệm cần tìm là $\\dfrac{%d}{%d} = %s$.' % (n, k, desc, k, n, da_val)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
