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


def bt_dang17_p1_b2_c9_ds6(self):
    # 3 hang, moi hang co n_a hinh tron (●), n_b hinh tam giac (▲), n_c hinh vuong (■)
    rows_data = []
    for _ in range(3):
        rows_data.append((random.randint(2, 4), random.randint(1, 3), random.randint(1, 2)))
    lbls = ['Đợt $1$', 'Đợt $2$', 'Đợt $3$']
    h_row = 0.65
    h_tot = 3 * h_row
    w_lbl = 1.6
    max_len = max(sum(r) for r in rows_data)
    w_tot = w_lbl + max_len * 0.48 + 0.35
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
        '\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (h_row, w_tot, h_row),
        '\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (2 * h_row, w_tot, 2 * h_row),
    ]
    for i, (na, nb, nc) in enumerate(rows_data):
        yc = h_tot - (i + 0.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, lbls[i]))
        slot = 0
        for _ in range(na):
            xc = w_lbl + 0.38 + slot * 0.46
            lines.append('\\fill[black] (%.2f,%.2f) circle (0.14);' % (xc, yc))
            slot += 1
        for _ in range(nb):
            xc = w_lbl + 0.38 + slot * 0.46
            lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;' % (xc, yc + 0.14, xc - 0.14, yc - 0.12, xc + 0.14, yc - 0.12))
            slot += 1
        for _ in range(nc):
            xc = w_lbl + 0.38 + slot * 0.46
            lines.append('\\draw[line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - 0.13, yc - 0.13, xc + 0.13, yc + 0.13))
            slot += 1
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    pic = '\n'.join(lines)
    tot_a = sum(r[0] for r in rows_data)
    tot_b = sum(r[1] for r in rows_data)
    tot_c = sum(r[2] for r in rows_data)
    tot_all = tot_a + tot_b + tot_c
    q_mode = random.choice([0, 1, 2])
    t_names = ['kết quả loại $1$ ($\\bullet$)', 'kết quả loại $2$ ($\\triangle$)', 'kết quả loại $3$ ($\\square$)']
    t_vals = [tot_a, tot_b, tot_c]
    ans = t_vals[q_mode]
    noidungcauhoi = 'Biểu đồ tranh dưới đây ghi lại kết quả phân loại qua $3$ đợt thực nghiệm (mỗi kí hiệu ứng với $1$ kết quả: $\\bullet$ là loại $1$, $\\triangle$ là loại $2$, $\\square$ là loại $3$):\\\\\n%s\nQua cả $3$ đợt, có tất cả bao nhiêu %s?' % (pic, t_names[q_mode])
    da = '$%d$' % ans
    pool = [v for v in [ans + 1, ans - 1, ans + 2, tot_all] if v > 0 and v != ans]
    ds = ['$%d$' % v for v in pool[:3]]
    parts = [str(r[q_mode]) for r in rows_data]
    loigiai = 'Đếm số %s ở từng đợt ta có: $%s + %s + %s = %d$.' % (t_names[q_mode], parts[0], parts[1], parts[2], ans)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
