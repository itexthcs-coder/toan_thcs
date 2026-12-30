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

def bt_dang10_p3_b6_c9_ds6(self):
    pos_list = sorted(random.sample(range(1, 10), 3))
    ak, bk, ck = pos_list
    N1 = random.choice([40, 50, 80, 100])
    N2 = random.choice([40, 50, 80, 100])
    ans = (ck * N1) // 10 - (ak * N2) // 10
    # note N1, N2 multiples of 10 so exact integers!
    kc = (ck * N1) // 10
    ka = (ak * N2) // 10
    kb = (bk * N1) // 10
    ans_full = kc + kb - ka
    while not (-999 <= ans_full <= 9999 and len(str(ans_full)) <= 4):
        N1 = 40
        kc = (ck * N1) // 10
        kb = (bk * N1) // 10
        ans_full = kc + kb - ka
    pic = _tikz_prob_axis3(pos_list, ['A', 'B', 'C'])
    noidungcauhoi = (
        'Cho đoạn thẳng biểu diễn khả năng xảy ra từ $0$ đến $1$ được chia làm $10$ phần bằng nhau với ba điểm $A, B, C$ như hình vẽ:\\\\\n%s\n'
        'Trong hai phép thử: phép thử thứ nhất thực hiện $%d$ lần có hai sự kiện $E_B, E_C$ đạt xác suất thực nghiệm đúng bằng giá trị tại $B$ và $C$; '
        'phép thử thứ hai thực hiện $%d$ lần có sự kiện $E_A$ đạt xác suất thực nghiệm bằng giá trị tại $A$. '
        'Tính tổng số lần xảy ra của $E_B$ và $E_C$ trừ đi số lần xảy ra của $E_A$.'
    ) % (pic, N1, N2)
    loigiai = (
        'Từ hình vẽ: $A = \\dfrac{%d}{10}$, $B = \\dfrac{%d}{10}$, $C = \\dfrac{%d}{10}$.\\\\\n'
        '- Số lần xảy ra của $E_B$ và $E_C$ là: $%d \\cdot \\dfrac{%d}{10} + %d \\cdot \\dfrac{%d}{10} = %d + %d = %d$.\\\\\n'
        '- Số lần xảy ra của $E_A$ là: $%d \\cdot \\dfrac{%d}{10} = %d$.\\\\\n'
        'Kết quả cần tìm là: $%d - %d = %d$.'
    ) % (ak, bk, ck, N1, bk, N1, ck, kb, kc, kb + kc, N2, ak, ka, kb + kc, ka, ans_full)
    return _p3_wrap(noidungcauhoi, str(ans_full), loigiai)
