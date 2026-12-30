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
def _tikz_prob_axis(m, k):
    w = 6.4
    step = w / float(m)
    xm = k * step
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0)--(%.2f,0);' % w,
    ]
    for i in range(m + 1):
        xi = i * step
        th = 0.14 if i in (0, m) else 0.08
        lines.append('\\draw[line width=0.8pt] (%.3f,%.3f)--(%.3f,%.3f);' % (xi, -th, xi, th))
    lines.append('\\node[below] at (0,-0.16) {$0$};')
    lines.append('\\node[below] at (%.2f,-0.16) {$1$};' % w)
    lines.append('\\fill (%.3f,0) circle (2pt) node[above=3pt] {$M$};' % xm)
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang5_p1_b6_c9_ds6(self):
    while True:
        m = random.choice([4, 5, 8, 10])
        k = random.randint(1, m - 1)
        fr = Fraction(k, m)
        if fr != Fraction(1, 2):
            break
    pic = _tikz_prob_axis(m, k)
    da = '$\\dfrac{%d}{%d}$' % (fr.numerator, fr.denominator)
    cands = []
    for dk in [-1, 1, 2]:
        kk = k + dk
        if 1 <= kk <= m - 1:
            f2 = Fraction(kk, m)
            if f2 != fr:
                cands.append('$\\dfrac{%d}{%d}$' % (f2.numerator, f2.denominator))
    if len(cands) < 3:
        for extra in ['$0$', '$1$', '$\\dfrac{1}{2}$', '$\\dfrac{1}{%d}$' % (m + 1)]:
            if extra != da and extra not in cands:
                cands.append(extra)
    ds = cands[:3]
    noidungcauhoi = 'Trên trục biểu diễn khả năng xảy ra từ $0$ đến $1$ được chia đều thành $%d$ phần bằng nhau dưới đây, điểm $M$ biểu diễn giá trị khả năng nào?\\\\\n%s' % (m, pic)
    loigiai = 'Đoạn từ $0$ đến $1$ được chia thành $%d$ phần bằng nhau; điểm $M$ nằm ở vạch thứ $%d$ kể từ $0$ nên biểu diễn giá trị $\\dfrac{%d}{%d} = \\dfrac{%d}{%d}$.' % (m, k, k, m, fr.numerator, fr.denominator)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
