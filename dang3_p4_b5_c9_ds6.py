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
def _tikz_spinner(sectors, arrow_idx=None, r_outer=1.68, lbl_ratio=0.69):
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

def bt_dang3_p4_b5_c9_ds6(self):
    while True:
        pool = sorted(random.sample(range(1, 13), 6))
        nums = pool + [random.choice(pool) for _ in range(4)]
        random.shuffle(nums)
        arr_idx = random.randint(0, 9)
        hit = nums[arr_idx]
        v0 = random.choice([v for v in pool if v != hit])
        distinct_vals = sorted(set(nums))
        if len(distinct_vals) == 6 and hit != v0:
            break
    secs_str = ['$%d$' % v for v in nums]
    pic = _tikz_spinner(secs_str, arrow_idx=arr_idx, r_outer=1.68, lbl_ratio=0.72)
    not_v0 = [v for v in distinct_vals if v != v0]
    ev1 = (hit % 2 == 0)
    ev2 = (hit > distinct_vals[2] or hit == v0)
    noidungcauhoi = (
        'Quay tấm bìa hình tròn chia thành $10$ hình quạt bằng nhau ghi các số như hình vẽ và quan sát vị trí mũi tên dừng lại:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trước khi quay, ta có đoán chắc chắn được mũi tên sẽ chỉ vào ô ghi số nào không? Vì sao? Liệt kê tập hợp các kết quả có thể phân biệt của thí nghiệm trên.\n'
        '\\item Liệt kê tập hợp các kết quả để sự kiện “Mũi tên không chỉ vào ô ghi số $%d$” xảy ra.\n'
        '\\item Ở lần quay minh họa trên hình vẽ, cho biết hai sự kiện “Mũi tên chỉ vào ô ghi số chẵn” và “Mũi tên chỉ vào ô ghi số lớn hơn $%d$ hoặc bằng $%d$” có xảy ra hay không?\n'
        '\\end{enumEX}'
    ) % (pic, v0, distinct_vals[2], v0)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Không thể đoán chắc chắn trước khi quay vì kết quả dừng lại của mũi tên là hoàn toàn ngẫu nhiên.\\\\\n'
        'Các giá trị phân biệt xuất hiện trên tấm bìa là $\\{%s\\}$, nên thí nghiệm có $6$ kết quả có thể phân biệt.\n'
        '\\item Loại bỏ giá trị $%d$, tập kết quả để sự kiện “Mũi tên không chỉ vào ô ghi số $%d$” xảy ra là $\\{%s\\}$.\n'
        '\\item Trên hình vẽ, mũi tên dừng ở ô ghi số $%d$:\\\\\n'
        '- Sự kiện “Mũi tên chỉ vào ô ghi số chẵn” %s (vì $%d$ là %s).\\\\\n'
        '- Sự kiện “Mũi tên chỉ vào ô ghi số lớn hơn $%d$ hoặc bằng $%d$” %s.\n'
        '\\end{enumEX}'
    ) % (
        '; '.join(str(x) for x in distinct_vals),
        v0, v0, '; '.join(str(x) for x in not_v0),
        hit,
        'xảy ra' if ev1 else 'không xảy ra', hit, 'số chẵn' if ev1 else 'số lẻ',
        distinct_vals[2], v0, 'xảy ra' if ev2 else 'không xảy ra'
    )
    return _p4_wrap(noidungcauhoi, loigiai)
