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
def _tikz_prob_axis3(pos_list, lbls):
    w = 7.0
    m = 10
    step = w / float(m)
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0)--(%.2f,0);' % w,
    ]
    for i in range(m + 1):
        xi = i * step
        th = 0.14 if i in (0, m) else 0.08
        lines.append('\\draw[line width=0.8pt] (%.3f,%.3f)--(%.3f,%.3f);' % (xi, -th, xi, th))
    lines.append('\\node[below] at (0,-0.18) {$0$};')
    lines.append('\\node[below] at (%.2f,-0.18) {$1$};' % w)
    for k, lb in zip(pos_list, lbls):
        xk = k * step
        lines.append('\\fill (%.3f,0) circle (2pt) node[above=3pt] {$%s$};' % (xk, lb))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang4_p2_b6_c9_ds6(self):
    pos_list = sorted(random.sample(range(1, 10), 3))
    a_k, b_k, c_k = pos_list
    pic = _tikz_prob_axis3(pos_list, ['A', 'B', 'C'])
    fa = Fraction(a_k, 10)
    fb = Fraction(b_k, 10)
    fc = Fraction(c_k, 10)
    s_fa = '\\dfrac{%d}{%d}' % (fa.numerator, fa.denominator)
    s_fb = '\\dfrac{%d}{%d}' % (fb.numerator, fb.denominator)
    diff_cb = _fmt_dec(Decimal(c_k - b_k) / Decimal(10))
    noidungcauhoi = 'Trên đoạn thẳng biểu diễn khả năng xảy ra từ $0$ đến $1$ được chia đều thành $10$ phần bằng nhau có ba điểm $A, B, C$ như hình vẽ:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    pairs = [
        [
            ('\\True Điểm $A$ biểu diễn khả năng xảy ra bằng $%s$ (tức $%d\\%%$)' % (s_fa, a_k * 10),
             'Đúng. Điểm $A$ ở vạch thứ $%d$, ứng với $\\dfrac{%d}{10} = %s = %d\\%%$.' % (a_k, a_k, s_fa, a_k * 10)),
            ('Điểm $A$ biểu diễn khả năng xảy ra bằng $%d\\%%$' % (a_k * 10 + 10),
             'Sai. Điểm $A$ ở vạch thứ $%d$ nên ứng với $%d\\%%$.' % (a_k, a_k * 10)),
        ],
        [
            ('\\True Sự kiện ứng với điểm $C$ có khả năng xảy ra cao hơn sự kiện ứng với điểm $B$ đúng $%s$' % diff_cb,
             'Đúng. Hiệu giá trị tại $C$ và $B$ là $%s - %s = %s$.' % (_fmt_dec(Decimal(c_k) / 10), _fmt_dec(Decimal(b_k) / 10), diff_cb)),
            ('Sự kiện ứng với điểm $B$ có khả năng xảy ra cao hơn sự kiện ứng với điểm $C$',
             'Sai. Điểm $C$ nằm bên phải điểm $B$ nên khả năng xảy ra cao hơn.'),
        ],
        [
            ('\\True Điểm $B$ biểu diễn phân số tối giản $%s$' % s_fb,
             'Đúng. $\\dfrac{%d}{10} = %s$.' % (b_k, s_fb)),
            ('Điểm $B$ biểu diễn giá trị $0,%d$ nhưng không phải khả năng của bất kì sự kiện nào vì chưa tới $1$' % (b_k + 1),
             'Sai. Điểm $B$ ứng với $0,%d$ và hoàn toàn là khả năng hợp lệ trong đoạn $[0; 1]$.' % b_k),
        ],
        [
            ('\\True Cả ba sự kiện ứng với $A, B, C$ đều thuộc nhóm “Có thể xảy ra” (không phải chắc chắn cũng không phải không bao giờ xảy ra)',
             'Đúng. Vì cả ba điểm đều nằm hẳn trong khoảng giữa $0$ và $1$.'),
            ('Sự kiện ứng với điểm $C$ là sự kiện luôn xảy ra',
             'Sai. Chỉ điểm $1$ mới biểu diễn sự kiện luôn xảy ra; $C$ nhỏ hơn $1$.'),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
