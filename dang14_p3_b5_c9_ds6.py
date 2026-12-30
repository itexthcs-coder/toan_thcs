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
def _tikz_spinner(sectors, arrow_idx=None, r_outer=1.65, lbl_ratio=0.68):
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
        xt, yt = lbl_ratio * r_outer * math.cos(rad_m), lbl_ratio * r_outer * math.sin(rad_m)
        lines.append('\\node at (%.3f,%.3f) {\\scriptsize %s};' % (xt, yt, lbl))
    lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (0,0) circle (0.16);')
    if arrow_idx is not None:
        ang_arr = 90.0 - (arrow_idx + 0.5) * step
        rad_arr = math.radians(ang_arr)
        ax1, ay1 = (r_outer + 0.52) * math.cos(rad_arr), (r_outer + 0.52) * math.sin(rad_arr)
        ax2, ay2 = (r_outer + 0.05) * math.cos(rad_arr), (r_outer + 0.05) * math.sin(rad_arr)
        lines.append('\\draw[->, line width=1.6pt] (%.3f,%.3f)--(%.3f,%.3f);' % (ax1, ay1, ax2, ay2))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang14_p3_b5_c9_ds6(self):
    while True:
        pool = sorted(random.sample(range(1, 16), random.choice([6, 7, 8])))
        nums = pool + [random.choice(pool) for _ in range(10 - len(pool))]
        random.shuffle(nums)
        k1 = random.choice([6, 7, 8, 9])
        d = random.choice([2, 3, 4])
        distinct_vals = sorted(set(nums))
        in_A = [v for v in distinct_vals if v < k1]
        in_B = [v for v in distinct_vals if v % d == 0]
        xor_vals = [v for v in distinct_vals if (v < k1) ^ (v % d == 0)]
        ans = len(xor_vals)
        if len(in_A) >= 2 and len(in_B) >= 2 and len(set(in_A) & set(in_B)) >= 1 and 2 <= ans <= 8:
            break
    secs_str = ['$%d$' % v for v in nums]
    pic = _tikz_spinner(secs_str, arrow_idx=None, r_outer=1.65, lbl_ratio=0.72)
    noidungcauhoi = (
        'Quay tấm bìa hình tròn chia thành $10$ hình quạt bằng nhau ghi các số như hình vẽ:\\\\\n%s\n'
        'Xét hai sự kiện: $A$: “Mũi tên chỉ vào ô ghi số nhỏ hơn $%d$” và $B$: “Mũi tên chỉ vào ô ghi số chia hết cho $%d$”. '
        'Hỏi có bao nhiêu kết quả có thể phân biệt trên tấm bìa làm cho đúng một trong hai sự kiện $A$ hoặc $B$ xảy ra?'
    ) % (pic, k1, d)
    loigiai = (
        'Tập các giá trị phân biệt trên tấm bìa là $S = \\{%s\\}$.\\\\\n'
        '- Tập giá trị để $A$ xảy ra ($< %d$): $\\{%s\\}$.\\\\\n'
        '- Tập giá trị để $B$ xảy ra ($\\vdots %d$): $\\{%s\\}$.\\\\\n'
        'Các giá trị làm cho đúng một trong hai sự kiện xảy ra gồm: $\\{%s\\}$.\\\\\n'
        'Vậy có $%d$ kết quả phân biệt.'
    ) % (
        '; '.join(str(x) for x in distinct_vals),
        k1, '; '.join(str(x) for x in in_A),
        d, '; '.join(str(x) for x in in_B),
        '; '.join(str(x) for x in xor_vals), ans
    )
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
