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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang9_p3_b2_c9_ds6(self):
    tc = random.choice([4, 5])
    # chia tc thanh 4 hang (moi hang 1 hoac 2 hoac 0,1,1,2)
    if tc == 4:
        c_list = [1, 1, 1, 1]
    else:
        c_list = [1, 2, 1, 1]
    random.shuffle(c_list)
    ta = random.randint(tc + 1, 3 * tc - 1)
    while ta % tc == 0:
        ta = random.randint(tc + 1, 3 * tc - 1)
    # phan bo ta vao 4 hang (moi hang 1..4)
    a_list = [1, 1, 1, 1]
    rem = ta - 4
    while rem > 0:
        idx = random.randint(0, 3)
        if a_list[idx] < 4:
            a_list[idx] += 1
            rem -= 1
    b_list = [random.randint(1, 2) for _ in range(4)]
    rows_data = list(zip(a_list, b_list, c_list))
    lbls = ['Đợt $1$', 'Đợt $2$', 'Đợt $3$', 'Đợt $4$']
    h_row = 0.62
    h_tot = 4 * h_row
    w_lbl = 1.65
    max_len = max(sum(r) for r in rows_data)
    w_tot = w_lbl + max_len * 0.44 + 0.35
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
    ]
    for r in range(1, 4):
        lines.append('\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (r * h_row, w_tot, r * h_row))
    for i, (na, nb, nc) in enumerate(rows_data):
        yc = h_tot - (i + 0.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, lbls[i]))
        slot = 0
        for _ in range(na):
            xc = w_lbl + 0.36 + slot * 0.42
            lines.append('\\fill[black] (%.2f,%.2f) circle (0.13);' % (xc, yc))
            slot += 1
        for _ in range(nb):
            xc = w_lbl + 0.36 + slot * 0.42
            lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;' % (xc, yc + 0.13, xc - 0.13, yc - 0.11, xc + 0.13, yc - 0.11))
            slot += 1
        for _ in range(nc):
            xc = w_lbl + 0.36 + slot * 0.42
            lines.append('\\draw[line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - 0.12, yc - 0.12, xc + 0.12, yc + 0.12))
            slot += 1
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    pic = '\n'.join(lines)
    ratio = Decimal(ta) / Decimal(tc)
    kq_str = _fmt_dec(ratio)
    noidungcauhoi = 'Biểu đồ tranh dưới đây ghi lại kết quả phân loại qua $4$ đợt thực nghiệm (mỗi kí hiệu ứng với $1$ lần: $\\bullet$ là loại $I$, $\\triangle$ là loại $II$, $\\square$ là loại $III$):\\\\\n%s\nTính tỉ số giữa tổng số kết quả loại $I$ và tổng số kết quả loại $III$ (viết kết quả dưới dạng số thập phân dùng dấu phẩy).' % pic
    loigiai = 'Đếm qua $4$ đợt ta có: tổng số kết quả loại $I$ ($\\bullet$) là $%d + %d + %d + %d = %d$; tổng số kết quả loại $III$ ($\\square$) là $%d + %d + %d + %d = %d$.\\\\\nTỉ số cần tìm là: $%d : %d = %s$. Vậy đáp án là $%s$.' % (a_list[0], a_list[1], a_list[2], a_list[3], ta, c_list[0], c_list[1], c_list[2], c_list[3], tc, ta, tc, kq_str, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
