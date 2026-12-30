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
def bt_dang12_p1_b6_c9_ds6(self):
    syms = ['X', 'Y', 'Z', 'T']
    while True:
        n = random.choice([50, 80, 100])
        c = [random.randint(8, n // 3) for _ in range(3)]
        c4 = n - sum(c)
        cnts = c + [c4]
        if c4 >= 8:
            idx = random.randint(0, 3)
            k_not = n - cnts[idx]
            fr = Fraction(k_not, n)
            fr_x = Fraction(cnts[idx], n)
            if fr != fr_x:
                break
    target = syms[idx]
    da = '$\\dfrac{%d}{%d}$' % (fr.numerator, fr.denominator)
    w_x = '$\\dfrac{%d}{%d}$' % (fr_x.numerator, fr_x.denominator)
    w_num = '$\\dfrac{%d}{%d}$' % (cnts[idx], k_not) if math.gcd(cnts[idx], k_not) == 1 else '$\\dfrac{%d}{%d}$' % (Fraction(cnts[idx], k_not).numerator, Fraction(cnts[idx], k_not).denominator)
    w_p1 = Fraction(k_not - 1, n)
    w3 = '$\\dfrac{%d}{%d}$' % (w_p1.numerator, w_p1.denominator)
    ds = [w_x, w_num, w3]
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\nLoại thẻ & $X$ & $Y$ & $Z$ & $T$ \\\\\n\\hline\nSố lần & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % tuple(cnts)
    noidungcauhoi = 'Rút ngẫu nhiên $1$ thẻ có hoàn lại từ hộp gồm bốn loại thẻ $X, Y, Z, T$ qua $%d$ lần, thu được bảng thống kê:\\\\\n%s\nXác suất thực nghiệm (dạng phân số tối giản) của sự kiện “Thẻ rút được \\textbf{không} phải loại $%s$” là:' % (n, tbl, target)
    loigiai = 'Số lần rút được thẻ khác loại $%s$ là: $%d - %d = %d$ (lần).\\\\\nXác suất thực nghiệm của sự kiện cần tìm là $\\dfrac{%d}{%d} = \\dfrac{%d}{%d}$.' % (target, n, cnts[idx], k_not, k_not, n, fr.numerator, fr.denominator)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
