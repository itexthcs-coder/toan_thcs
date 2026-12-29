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

def bt_dang13_p2_b3_c7_ds6(self):
    # Dạng 13: Tìm số nguyên nằm giữa hai số thập phân sau khi làm tròn
    a_int = randint(2, 6)
    a_dec = random.choice([18, 34, 62, 84])
    a_val = -Decimal('%d.%02d' % (a_int, a_dec))
    b_int = randint(2, 5)
    b_dec = random.choice([14, 42, 58, 76])
    b_val = Decimal('%d.%02d' % (b_int, b_dec))

    ra = _round_dec(a_val, '1')
    rb = _round_dec(b_val, '1')

    # integers strictly between a_val and b_val: -a_int .. b_int
    ints_orig = list(range(-a_int, b_int + 1))
    ints_round = [k for k in range(int(ra) - 1, int(rb) + 2) if ra <= Decimal(k) <= rb]
    cnt_orig = len(ints_orig)
    sum_orig = sum(ints_orig)
    max_int = b_int
    min_int = -a_int

    sa, sb = _fmt_dec_fixed(a_val, 2), _fmt_dec_fixed(b_val, 2)
    sra, srb = _fmt_dec_fixed(ra, 0), _fmt_dec_fixed(rb, 0)

    noidungcauhoi = ('Cho hai số thập phân $a = %s$ và $b = %s$. Gọi $a\'$ và $b\'$ lần lượt là kết quả làm tròn của $a$ và $b$ đến hàng đơn vị. Xét tính đúng, sai của các khẳng định sau:' % (sa, sb))
    p1 = [
        ('\\True Kết quả làm tròn là $a\' = %s$ và $b\' = %s$' % (sra, srb),
         'Đúng. Làm tròn đến hàng đơn vị ta được $a\' = %s$ và $b\' = %s$.' % (sra, srb)),
        ('Kết quả làm tròn là $a\' = %s$ và $b\' = %s$' % (_fmt_dec_fixed(ra - Decimal('1'), 0), srb),
         'Sai. Làm tròn số âm $%s$ đến hàng đơn vị phải được $%s$.' % (sa, sra))
    ]
    p2 = [
        ('\\True Có tất cả $%d$ số nguyên $x$ thỏa mãn $a < x < b$' % cnt_orig,
         'Đúng. Các số nguyên thỏa mãn $%s < x < %s$ là từ $%d$ đến $%d$, gồm $%d - (%d) + 1 = %d$ số.' % (sa, sb, min_int, max_int, max_int, min_int, cnt_orig)),
        ('Có tất cả $%d$ số nguyên $x$ thỏa mãn $a < x < b$' % (cnt_orig - 1),
         'Sai. Từ $%d$ đến $%d$ có tất cả $%d$ số nguyên.' % (min_int, max_int, cnt_orig))
    ]
    p3 = [
        ('\\True Tổng tất cả các số nguyên $x$ thỏa mãn $a < x < b$ bằng $%d$' % sum_orig,
         'Đúng. Tổng các số nguyên từ $%d$ đến $%d$ bằng $%d$.' % (min_int, max_int, sum_orig)),
        ('Tổng tất cả các số nguyên $x$ thỏa mãn $a < x < b$ bằng $%d$' % (sum_orig + 3),
         'Sai. Tổng các số nguyên từ $%d$ đến $%d$ bằng $%d$.' % (min_int, max_int, sum_orig))
    ]
    p4 = [
        ('\\True Tích $a\' \\cdot b\'$ bằng $%s$' % _fmt_int_sep(int(ra * rb)),
         'Đúng. Ta có $a\' \\cdot b\' = (%s) \\cdot %s = %s$.' % (sra, srb, _fmt_int_sep(int(ra * rb)))),
        ('Tất cả các số nguyên thỏa mãn $a < x < b$ đều đồng thời thỏa mãn $a\' < x < b\'$'
         if (min_int <= int(ra) or max_int >= int(rb))
         else 'Không có số nguyên nào thỏa mãn $a\' \\le x \\le b\'$',
         'Sai. Các số nguyên trong khoảng $(%s; %s)$ là $%d, \\ldots, %d$; còn $a\' = %s, b\' = %s$.' % (sa, sb, min_int, max_int, sra, srb))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
