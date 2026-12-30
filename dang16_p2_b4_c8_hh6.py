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


def bt_dang16_p2_b4_c8_hh6(self):
    # Real-world 1: Bap benh (H.8.35 SGK tr.55)
    L_10 = random.choice([24, 30, 36, 40])
    L_m = Decimal(str(L_10)) / Decimal('10')
    half_m = L_m / Decimal('2')
    half_cm = L_10 * 10 // 2
    cut_10 = random.choice([4, 6])
    cut_m = Decimal(str(cut_10)) / Decimal('10')
    new_L_m = L_m - cut_m
    new_half_m = new_L_m / Decimal('2')
    shift_m = cut_m / Decimal('2')
    s_L = _fmt_dec(L_m)
    s_half = _fmt_dec(half_m)
    s_cut = _fmt_dec(cut_m)
    s_newL = _fmt_dec(new_L_m)
    s_newhalf = _fmt_dec(new_half_m)
    s_shift = _fmt_dec(shift_m)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0.9);\n'
        '\\coordinate (M) at (3,0.9);\n'
        '\\coordinate (B) at (6,0.9);\n'
        '\\draw[line width=1.4pt] (A)--(B);\n'
        '\\draw[line width=1pt] (2.6,0)--(3.4,0)--(3,0.9)--cycle;\n'
        '\\draw[line width=1pt] (-0.3,0)--(6.3,0);\n'
        '\\fill (A) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (M) circle (1.2pt) node[above] {$M$};\n'
        '\\fill (B) circle (1.2pt) node[above] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Để làm một chiếc bập bênh thăng bằng, người ta dùng một thanh gỗ thẳng $AB$ dài $%s\\text{ m}$ gắn lên trục đỡ tại điểm $M$ là trung điểm của thanh gỗ $AB$ (như hình vẽ).\\\n%s' % (s_L, tikz))
    pair1 = (
        ('\\True Điểm gắn trục $M$ cách mỗi đầu thanh gỗ $A, B$ một khoảng bằng $%s\\text{ m}$' % s_half,
         'Đúng. Vì $M$ là trung điểm của $AB$ nên $MA = MB = \\dfrac{AB}{2} = \\dfrac{%s}{2} = %s\\text{ (m)}$.' % (s_L, s_half)),
        ('Điểm gắn trục $M$ cách đầu thanh gỗ $A$ một khoảng bằng $%d\\text{ cm}$' % (half_cm // 10),
         'Sai. Đổi $%s\\text{ m} = %d\\text{ cm}$, nên mỗi nửa dài $%d\\text{ cm}$ (tức $%s\\text{ m}$).' % (s_half, half_cm, half_cm, s_half)),
    )
    pair2 = (
        ('\\True Đổi ra xăng-ti-mét, khoảng cách từ trục $M$ đến mỗi đầu thanh gỗ là $%d\\text{ cm}$' % half_cm,
         'Đúng. Ta có $%s\\text{ m} = %d\\text{ cm}$, suy ra $MA = MB = %d\\text{ cm}$.' % (s_half, half_cm, half_cm)),
        ('Hai đoạn thẳng $MA$ và $MB$ không bằng nhau nếu thanh gỗ đặt nằm ngang' % (),
         'Sai. Vì $M$ là trung điểm của thanh gỗ $AB$ nên luôn có $MA = MB$.' % ()),
    )
    pair3 = (
        ('\\True Nếu bác thợ cắt bớt ở đầu $B$ một đoạn dài $%s\\text{ m}$ thì trung điểm mới $M\'$ của phần thanh gỗ còn lại cách đầu $A$ một khoảng $%s\\text{ m}$' % (s_cut, s_newhalf),
         'Đúng. Phần thanh gỗ còn lại dài $%s - %s = %s\\text{ m}$, nên trung điểm mới $M\'$ cách đầu $A$ là $\\dfrac{%s}{2} = %s\\text{ (m)}$.' % (s_L, s_cut, s_newL, s_newL, s_newhalf)),
        ('Nếu bác thợ cắt bớt ở đầu $B$ một đoạn dài $%s\\text{ m}$ thì trung điểm mới cách đầu $A$ một khoảng $%s\\text{ m}$' % (s_cut, s_half),
         'Sai. Khi cắt bớt đầu $B$, chiều dài thanh gỗ còn $%s\\text{ m}$ nên trung điểm mới dịch về phía $A$, cách $A$ một khoảng $%s\\text{ m}$.' % (s_newL, s_newhalf)),
    )
    pair4 = (
        ('\\True Khi cắt bớt $%s\\text{ m}$ ở đầu $B$, trục đỡ mới phải dịch chuyển một đoạn bằng $%s\\text{ m}$ về phía $A$' % (s_cut, s_shift),
         'Đúng. Khoảng cách dịch chuyển là $MM\' = MA - M\'A = %s - %s = %s\\text{ (m)}$.' % (s_half, s_newhalf, s_shift)),
        ('Khi cắt bớt $%s\\text{ m}$ ở đầu $B$, khoảng cách từ trục cũ $M$ tới đầu mới là $%s\\text{ m}$' % (s_cut, s_L),
         'Sai. Đầu mới cách $M$ một khoảng $%s - %s = %s\\text{ m}$.' % (s_half, s_cut, _fmt_dec(half_m - cut_m))),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
