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
def bt_dang10_p1_b6_c9_ds6(self):
    labels = ['A', 'B', 'C', 'D']
    while True:
        n = random.choice([40, 50, 80, 100])
        c0 = random.randint(6, n // 3)
        c1 = random.randint(6, n // 3)
        c2 = random.randint(6, n // 3)
        c3 = n - (c0 + c1 + c2)
        cnts = [c0, c1, c2, c3]
        if c3 >= 6 and len(set(cnts)) == 4:
            break
    idx = random.randint(0, 3)
    target = labels[idx]
    k = cnts[idx]
    fr = Fraction(k, n)
    da = '$\\dfrac{%d}{%d}$' % (fr.numerator, fr.denominator)
    cands = []
    for j in range(4):
        if j != idx:
            fj = Fraction(cnts[j], n)
            s_fj = '$\\dfrac{%d}{%d}$' % (fj.numerator, fj.denominator)
            if s_fj != da and s_fj not in cands:
                cands.append(s_fj)
    while len(cands) < 3:
        cands.append('$\\dfrac{%d}{%d}$' % (fr.denominator, fr.numerator))
    ds = cands[:3]
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\nKí hiệu & $A$ & $B$ & $C$ & $D$ \\\\\n\\hline\nSố lần & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (c0, c1, c2, c3)
    noidungcauhoi = 'Thực hiện thí nghiệm lấy ngẫu nhiên $1$ thẻ có hoàn lại từ hộp chứa các thẻ ghi kí hiệu $A, B, C, D$ qua $%d$ lần và thu được bảng kết quả sau:\\\\\n%s\nXác suất thực nghiệm (dạng phân số tối giản) của sự kiện “Lấy được thẻ ghi kí hiệu $%s$” là:' % (n, tbl, target)
    loigiai = 'Tổng số lần thực hiện thí nghiệm là $%d + %d + %d + %d = %d$.\\\\\nSố lần lấy được thẻ ghi kí hiệu $%s$ là $%d$.\\\\\nXác suất thực nghiệm cần tìm là $\\dfrac{%d}{%d} = \\dfrac{%d}{%d}$.' % (c0, c1, c2, c3, n, target, k, k, n, fr.numerator, fr.denominator)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
