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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang4_p2_b2_c9_ds6(self):
    sides = random.sample([3, 4, 5, 6, 8], 4)
    lens = [random.randint(3, 8) for _ in range(4)]
    perims = [s * l for s, l in zip(sides, lens)]
    while len(set(perims)) < 4:
        lens = [random.randint(3, 9) for _ in range(4)]
        perims = [s * l for s, l in zip(sides, lens)]
    names = ['$G_1$', '$G_2$', '$G_3$', '$G_4$']
    idx_max_s = sides.index(max(sides))
    idx_max_p = perims.index(max(perims))
    idx_min_p = perims.index(min(perims))
    sum_p = sum(perims)
    avg_p = _fmt_dec((Decimal(sum_p) / Decimal(4)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    noidungcauhoi = (
        'Bảng thống kê sau ghi thông tin về bốn đa giác đều $G_1, G_2, G_3, G_4$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Đa giác đều & $G_1$ & $G_2$ & $G_3$ & $G_4$ \\\\\n'
        '\\hline\n'
        'Số cạnh & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Độ dài mỗi cạnh ($\\text{cm}$) & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Chu vi ($\\text{cm}$) & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Xét tính đúng sai của các khẳng định sau:'
    ) % (sides[0], sides[1], sides[2], sides[3], lens[0], lens[1], lens[2], lens[3], perims[0], perims[1], perims[2], perims[3])
    p1 = (
        ('\\True Đa giác %s có chu vi lớn nhất bằng $%d\\text{ cm}$' % (names[idx_max_p], perims[idx_max_p]),
         'Đúng. Trong bốn giá trị chu vi ($%s\\text{ cm}$), giá trị lớn nhất là $%d\\text{ cm}$ của %s.' % (', '.join(str(x) for x in perims), perims[idx_max_p], names[idx_max_p])),
        ('Đa giác %s có chu vi lớn nhất' % names[idx_min_p],
         'Sai. Đa giác %s có chu vi nhỏ nhất ($%d\\text{ cm}$).' % (names[idx_min_p], perims[idx_min_p])),
    )
    p2 = (
        ('\\True Hiệu giữa chu vi lớn nhất và chu vi nhỏ nhất bằng $%d\\text{ cm}$' % (perims[idx_max_p] - perims[idx_min_p]),
         'Đúng. Hiệu cần tìm là $%d - %d = %d\\text{ (cm)}$.' % (perims[idx_max_p], perims[idx_min_p], perims[idx_max_p] - perims[idx_min_p])),
        ('Hiệu giữa chu vi lớn nhất và chu vi nhỏ nhất bằng $%d\\text{ cm}$' % (perims[idx_max_p] - perims[idx_min_p] + 3),
         'Sai. Hiệu đúng bằng $%d - %d = %d\\text{ cm}$.' % (perims[idx_max_p], perims[idx_min_p], perims[idx_max_p] - perims[idx_min_p])),
    )
    p3 = (
        ('\\True Tổng chu vi của cả bốn đa giác đều bằng $%d\\text{ cm}$' % sum_p,
         'Đúng. Tổng chu vi là $%d + %d + %d + %d = %d\\text{ (cm)}$.' % (perims[0], perims[1], perims[2], perims[3], sum_p)),
        ('Tổng chu vi của cả bốn đa giác đều bằng $%d\\text{ cm}$' % (sum_p - 4),
         'Sai. Tổng chu vi đúng bằng $%d\\text{ cm}$.' % sum_p),
    )
    p4 = (
        ('\\True Đa giác có nhiều cạnh nhất là %s (với $%d$ cạnh) và trung bình cộng chu vi của bốn đa giác là $%s\\text{ cm}$' % (names[idx_max_s], sides[idx_max_s], avg_p),
         'Đúng. %s có $%d$ cạnh (lớn nhất); trung bình cộng chu vi là $\\dfrac{%d}{4} = %s\\text{ cm}$.' % (names[idx_max_s], sides[idx_max_s], sum_p, avg_p)),
        ('Đơn vị đo của dòng ``Số cạnh\'\' là $\\text{cm}$',
         'Sai. ``Số cạnh\'\' là số đếm không có đơn vị $\\text{cm}$; chỉ độ dài cạnh và chu vi mới có đơn vị $\\text{cm}$.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
