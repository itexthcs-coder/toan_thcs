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

def _tikz_spinner(sectors, arrow_idx=None, r_outer=1.65):
    n = len(sectors)
    step = 360.0 / float(n)
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0) circle (%.2f);' % r_outer,
    ]
    for i, lbl in enumerate(sectors):
        ang = 90.0 - i * step
        ang_mid = 90.0 - (i + 0.5) * step
        rad_a = math.radians(ang)
        rad_m = math.radians(ang_mid)
        x1, y1 = 0.16 * math.cos(rad_a), 0.16 * math.sin(rad_a)
        x2, y2 = r_outer * math.cos(rad_a), r_outer * math.sin(rad_a)
        lines.append('\\draw[line width=0.8pt] (%.3f,%.3f)--(%.3f,%.3f);' % (x1, y1, x2, y2))
        xt, yt = 0.66 * r_outer * math.cos(rad_m), 0.66 * r_outer * math.sin(rad_m)
        lines.append('\\node at (%.3f,%.3f) {%s};' % (xt, yt, lbl))
    lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (0,0) circle (0.16);')
    if arrow_idx is not None:
        ang_arr = 90.0 - (arrow_idx + 0.5) * step
        rad_arr = math.radians(ang_arr)
        ax1, ay1 = (r_outer + 0.55) * math.cos(rad_arr), (r_outer + 0.55) * math.sin(rad_arr)
        ax2, ay2 = (r_outer + 0.05) * math.cos(rad_arr), (r_outer + 0.05) * math.sin(rad_arr)
        lines.append('\\draw[->, line width=1.6pt] (%.3f,%.3f)--(%.3f,%.3f);' % (ax1, ay1, ax2, ay2))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang6_p1_b5_c9_ds6(self):
    nums = [1, 2, 3, 4, 5, 6, 7, 8]
    random.shuffle(nums)
    secs = ['$%d$' % k for k in nums]
    arr_i = random.randint(0, 7)
    val = nums[arr_i]
    pic = _tikz_spinner(secs, arrow_idx=arr_i)
    # Build 1 True event and 3 False events about val
    parity_t = 'số chẵn' if val % 2 == 0 else 'số lẻ'
    parity_f = 'số lẻ' if val % 2 == 0 else 'số chẵn'
    other1 = nums[(arr_i + 1) % 8]
    other2 = nums[(arr_i + 2) % 8]
    da = 'Mũi tên chỉ vào ô ghi số $%d$ hoặc $%d$' % (min(val, other1), max(val, other1))
    ds = [
        'Mũi tên chỉ vào ô ghi %s' % parity_f,
        'Mũi tên chỉ vào ô ghi số $%d$' % other2,
        'Mũi tên chỉ vào ô ghi số lớn hơn $8$',
    ]
    noidungcauhoi = 'Quay tấm bìa chia $8$ ô đánh số từ $1$ đến $8$, khi dừng lại mũi tên chỉ vào ô số $%d$ như hình vẽ:\\\\\n%s\nSự kiện nào sau đây \\textbf{xảy ra}?' % (val, pic)
    loigiai = 'Vì mũi tên chỉ vào ô ghi số $%d$ (là %s) nên sự kiện ``Mũi tên chỉ vào ô ghi số $%d$ hoặc $%d$\'\' xảy ra.' % (val, parity_t, min(val, other1), max(val, other1))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
