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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D


def _fmt_int_sep(n):
    s = str(abs(int(n)))
    if len(s) >= 4:
        parts = []
        while s:
            parts.append(s[-3:])
            s = s[:-3]
        out = '\\,'.join(reversed(parts))
    else:
        out = s
    if n < 0:
        return '-' + out
    return out


def _fmt_dec_exact(val):
    d = val if isinstance(val, Decimal) else Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    if '.' in s:
        ip, fp = s.split('.')
        return _fmt_int_sep(int(ip)) + ',' + fp if not ip.startswith('-') else '-' + _fmt_int_sep(abs(int(ip))) + ',' + fp
    return _fmt_int_sep(int(s))


def _fmt_dec_fixed(val, places):
    d = val if isinstance(val, Decimal) else Decimal(str(val))
    if places <= 0:
        return _fmt_int_sep(int(d))
    s = format(d, '.%df' % places)
    ip, fp = s.split('.')
    if ip == '-0' and Decimal(s) == 0:
        ip = '0'
    if ip.startswith('-'):
        return '-' + _fmt_int_sep(abs(int(ip))) + ',' + fp
    return _fmt_int_sep(int(ip)) + ',' + fp


def _round_dec(d, q_str):
    q = Decimal(q_str)
    res = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if d < 0 and res != 0:
        res = -res
    return res


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang19_p2_b3_c7_ds6(self):
    # Dạng 19 (Thực tế + TikZ): Chia đều thanh gỗ thành các đoạn bằng nhau và làm tròn độ dài (Bài 7.14 B30)
    k = random.choice([3, 6, 7])
    L = Decimal('%d.%d%d' % (randint(5, 11), randint(1, 8), randint(2, 8)))
    while (L * Decimal('100')) % Decimal(k) == 0:
        L += Decimal('0.01')

    seg = L / Decimal(k)
    r_seg_1 = _round_dec(seg, '0.1')
    r_seg_2 = _round_dec(seg, '0.01')
    total_from_r1 = Decimal(k) * r_seg_1
    diff_L = abs(L - total_from_r1)

    sL = _fmt_dec_fixed(L, 2)
    sr1 = _fmt_dec_fixed(r_seg_1, 1)
    sr2 = _fmt_dec_fixed(r_seg_2, 2)

    # Fixed TikZ showing a bar partitioned into schematic equal segments
    tikz_lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0) rectangle (6,0.55);'
    ]
    step_x = 6.0 / k
    for i in range(1, k):
        tikz_lines.append('\\draw[line width=1pt, dashed] (%.2f,0) -- (%.2f,0.55);' % (i * step_x, i * step_x))
    tikz_lines.append('\\draw[line width=1pt, <->] (0,0.85) -- (6,0.85) node[midway, above=2pt] {$L = %s\\text{ m}$};' % sL)
    tikz_lines.append('\\node[below=3pt] at (3,0) {Chia thành $%d$ đoạn bằng nhau};' % k)
    tikz_lines.append('\\end{tikzpicture}')
    tikz_lines.append('\\end{center}')
    tikz = '\n'.join(tikz_lines)

    noidungcauhoi = ('Chia đều một thanh gỗ dài $%s\\text{ m}$ thành $%d$ đoạn bằng nhau (như hình minh họa). Xét tính đúng, sai của các khẳng định sau:\n%s' % (sL, k, tikz))

    p1 = [
        ('\\True Độ dài mỗi đoạn gỗ sau khi làm tròn đến hàng phần mười là $%s\\text{ m}$' % sr1,
         'Đúng. Độ dài mỗi đoạn là $%s : %d = %s\\ldots\\text{ (m)}$, làm tròn đến hàng phần mười được $%s\\text{ m}$.' % (sL, k, _fmt_dec_fixed(seg, 4), sr1)),
        ('Độ dài mỗi đoạn gỗ sau khi làm tròn đến hàng phần mười là $%s\\text{ m}$' % _fmt_dec_fixed(r_seg_1 + Decimal('0.2'), 1),
         'Sai. Phép chia $%s : %d = %s\\ldots$, làm tròn đến hàng phần mười phải được $%s\\text{ m}$.' % (sL, k, _fmt_dec_fixed(seg, 4), sr1))
    ]
    p2 = [
        ('\\True Độ dài mỗi đoạn gỗ sau khi làm tròn đến hàng phần trăm là $%s\\text{ m}$' % sr2,
         'Đúng. Vì $%s : %d = %s\\ldots$ nên làm tròn đến hàng phần trăm được $%s\\text{ m}$.' % (sL, k, _fmt_dec_fixed(seg, 4), sr2)),
        ('Độ dài mỗi đoạn gỗ sau khi làm tròn đến hàng phần trăm là $%s\\text{ m}$' % _fmt_dec_fixed(r_seg_2 + Decimal('0.03'), 2),
         'Sai. Kết quả làm tròn đến hàng phần trăm đúng là $%s\\text{ m}$.' % sr2)
    ]
    p3 = [
        ('\\True Nếu lấy $%d$ đoạn, mỗi đoạn dài $%s\\text{ m}$ thì tổng độ dài thu được là $%s\\text{ m}$' % (k, sr1, _fmt_dec_exact(total_from_r1)),
         'Đúng. Tổng độ dài bằng $%d \\cdot %s = %s\\text{ (m)}$.' % (k, sr1, _fmt_dec_exact(total_from_r1))),
        ('Nếu lấy $%d$ đoạn, mỗi đoạn dài $%s\\text{ m}$ thì tổng độ dài luôn đúng bằng $%s\\text{ m}$' % (k, sr1, sL),
         'Sai. Khi tính theo số đo đã làm tròn $%s\\text{ m}$, tổng độ dài là $%d \\cdot %s = %s\\text{ m} \\ne %s\\text{ m}$.' % (sr1, k, sr1, _fmt_dec_exact(total_from_r1), sL))
    ]
    p4 = [
        ('\\True Độ chênh lệch giữa độ dài ban đầu $%s\\text{ m}$ và tổng độ dài $%d$ đoạn làm tròn đến hàng phần mười bằng $%s\\text{ m}$' % (sL, k, _fmt_dec_exact(diff_L)),
         'Đúng. Độ chênh lệch là $|%s - %s| = %s\\text{ (m)}$.' % (sL, _fmt_dec_exact(total_from_r1), _fmt_dec_exact(diff_L))),
        ('Mỗi đoạn gỗ có độ dài tính theo xăng-ti-mét (làm tròn đến hàng đơn vị) nhỏ hơn $50\\text{ cm}$',
         'Sai. Độ dài mỗi đoạn bằng $%s\\text{ m} = %s\\text{ cm} > 50\\text{ cm}$.' % (sr2, _fmt_dec_exact(r_seg_2 * Decimal(100))))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
