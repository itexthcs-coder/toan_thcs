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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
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

def bt_dang2_p4_b6_c9_ds6(self):
    n = random.choice([40, 50, 80, 100])
    pos = sorted(random.sample(range(1, 10), 3))
    pm, pn, pp = pos
    # Assign to E1, E2, E3 in shuffled order
    perm = list(pos)
    random.shuffle(perm)
    k1, k2, k3 = (perm[0] * n) // 10, (perm[1] * n) // 10, (perm[2] * n) // 10
    lbl_map = {pos[0]: '$M$', pos[1]: '$N$', pos[2]: '$P$'}
    pic = _tikz_prob_axis3(pos, ['M', 'N', 'P'])
    def fmt_all(k):
        fr = Fraction(k, n)
        dec = _fmt_dec(Decimal(k) / Decimal(n))
        pct = (k * 100) // n
        return '\\dfrac{%d}{%d}' % (fr.numerator, fr.denominator), dec, pct
    f1, d1, p1 = fmt_all(k1)
    f2, d2, p2 = fmt_all(k2)
    f3, d3, p3 = fmt_all(k3)
    noidungcauhoi = (
        'Khi thực hiện một thí nghiệm ngẫu nhiên $%d$ lần, người ta ghi nhận số lần xảy ra của ba sự kiện $E_1, E_2, E_3$ lần lượt là $%d; %d; %d$ lần.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xác suất thực nghiệm của mỗi sự kiện $E_1, E_2, E_3$ và biểu diễn dưới ba dạng: phân số tối giản, số thập phân, tỉ số phần trăm.\n'
        '\\item Quan sát trục biểu diễn khả năng xảy ra từ $0$ đến $1$ (chia làm $10$ phần bằng nhau) dưới đây và cho biết các điểm $M, N, P$ lần lượt tương ứng với khả năng của sự kiện nào?\\\\\n%s\n'
        '\\end{enumEX}'
    ) % (n, k1, k2, k3, pic)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xác suất thực nghiệm cho từng sự kiện:\\\\\n'
        '- $E_1$: $\\dfrac{%d}{%d} = %s = %s = %d\\%%$.\\\\\n'
        '- $E_2$: $\\dfrac{%d}{%d} = %s = %s = %d\\%%$.\\\\\n'
        '- $E_3$: $\\dfrac{%d}{%d} = %s = %s = %d\\%%$.\n'
        '\\item Trên trục khả năng, ba điểm có giá trị $M = 0,%d$, $N = 0,%d$, $P = 0,%d$.\\\\\n'
        'Đối chiếu với kết quả ở câu a, ta có: $E_1$ ứng với điểm %s; $E_2$ ứng với điểm %s; $E_3$ ứng với điểm %s.\n'
        '\\end{enumEX}'
    ) % (
        k1, n, f1, d1, p1,
        k2, n, f2, d2, p2,
        k3, n, f3, d3, p3,
        pm, pn, pp,
        lbl_map[perm[0]], lbl_map[perm[1]], lbl_map[perm[2]]
    )
    return _p4_wrap(noidungcauhoi, loigiai)
