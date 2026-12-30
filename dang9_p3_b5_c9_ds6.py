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
def _tikz_two_spinners(sec1, sec2, r_outer=1.35, lbl_ratio=0.66):
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    centers = [(0.0, 'Tấm bìa $A$', sec1), (4.4, 'Tấm bìa $B$', sec2)]
    for cx, title, secs in centers:
        n = len(secs)
        step = 360.0 / float(n)
        lines.append('\\draw[line width=1pt] (%.2f,0) circle (%.2f);' % (cx, r_outer))
        for i, lbl in enumerate(secs):
            ang = 90.0 - i * step
            ang_mid = 90.0 - (i + 0.5) * step
            rad_a = math.radians(ang)
            rad_m = math.radians(ang_mid)
            x1, y1 = cx + 0.14 * math.cos(rad_a), 0.14 * math.sin(rad_a)
            x2, y2 = cx + r_outer * math.cos(rad_a), r_outer * math.sin(rad_a)
            lines.append('\\draw[line width=0.8pt] (%.3f,%.3f)--(%.3f,%.3f);' % (x1, y1, x2, y2))
            xt, yt = cx + lbl_ratio * r_outer * math.cos(rad_m), lbl_ratio * r_outer * math.sin(rad_m)
            lines.append('\\node at (%.3f,%.3f) {\\scriptsize $%s$};' % (xt, yt, lbl))
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) circle (0.14);' % cx)
        lines.append('\\node[below] at (%.2f,%.2f) {%s};' % (cx, -(r_outer + 0.18), title))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang9_p3_b5_c9_ds6(self):
    primes = {2, 3, 5, 7, 11, 13, 17, 19, 23}
    while True:
        sec1 = random.sample(range(1, 10), 4)
        sec2 = random.sample(range(1, 11), 5)
        mode = random.choice([1, 2])
        if mode == 1:
            fav = [(x, y) for x in sec1 for y in sec2 if (x + y) in primes]
            cond_s = '$x + y$ là số nguyên tố'
        else:
            k_diff = random.choice([2, 3])
            fav = [(x, y) for x in sec1 for y in sec2 if abs(x - y) <= k_diff and (x * y) % 2 == 0]
            cond_s = '$|x - y| \\le %d$ đồng thời $x \\cdot y$ là số chẵn' % k_diff
        ans = len(fav)
        if 3 <= ans <= 14:
            break
    pic = _tikz_two_spinners([str(v) for v in sec1], [str(v) for v in sec2])
    fav_s = ', '.join('(%d; %d)' % (u, v) for u, v in fav)
    noidungcauhoi = (
        'Cho hai tấm bìa hình tròn $A$ (chia $4$ hình quạt bằng nhau) và $B$ (chia $5$ hình quạt bằng nhau) như hình vẽ:\\\\\n%s\n'
        'Quay lần lượt hai tấm bìa và ghi lại cặp số $(x; y)$, trong đó $x$ là số ở tấm bìa $A$ và $y$ là số ở tấm bìa $B$. '
        'Có bao nhiêu cặp kết quả $(x; y)$ thuận lợi cho sự kiện: “%s”?'
    ) % (pic, cond_s)
    loigiai = (
        'Số cặp $(x; y)$ có thể xảy ra là $4 \\cdot 5 = 20$.\\\\\n'
        'Liệt kê các cặp $(x; y)$ thỏa mãn %s:\\\\\n%s.\\\\\n'
        'Đếm được tất cả $%d$ cặp kết quả thuận lợi.'
    ) % (cond_s, fav_s, ans)
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
