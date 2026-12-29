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

def bt_dang5_p2_b3_c7_ds6(self):
    # Dạng 5: So sánh làm tròn trực tiếp một lần và làm tròn tuần tự qua nhiều hàng
    ip = randint(5, 35)
    d1 = 4
    d2 = randint(5, 9)
    d3 = randint(1, 9)
    # x = ip.4(5..9)d3 -> direct unit = ip, seq (hund -> tenth -> unit) = ip.5 -> ip+1!
    x_val = Decimal('%d.%d%d%d' % (ip, d1, d2, d3))
    sx = _fmt_dec_fixed(x_val, 3)

    r_direct_unit = _round_dec(x_val, '1')              # ip
    r_tenth = _round_dec(x_val, '0.1')                  # ip.5
    r_seq_unit = _round_dec(r_tenth, '1')               # ip + 1
    r_hund = _round_dec(x_val, '0.01')
    r_seq2 = _round_dec(_round_dec(r_hund, '0.1'), '1') # always ip+1 since d2 >= 5 so r_hund >= ip.45

    noidungcauhoi = ('Cho số thập phân $m = %s$. Xét hai cách làm tròn số $m$ đến hàng đơn vị: Cách 1 làm tròn trực tiếp số $m$ đến hàng đơn vị; Cách 2 làm tròn $m$ đến hàng phần mười, sau đó lấy kết quả vừa tìm được làm tròn tiếp đến hàng đơn vị. Xét tính đúng, sai của các khẳng định sau:' % sx)
    p1 = [
        ('\\True Theo Cách 1, làm tròn trực tiếp số $m$ đến hàng đơn vị được kết quả là $%s$' % _fmt_dec_fixed(r_direct_unit, 0),
         'Đúng. Chữ số hàng phần mười của $m$ là $4 < 5$ nên làm tròn trực tiếp đến hàng đơn vị được $%s$.' % _fmt_dec_fixed(r_direct_unit, 0)),
        ('Theo Cách 1, làm tròn trực tiếp số $m$ đến hàng đơn vị được kết quả là $%s$' % _fmt_dec_fixed(r_seq_unit, 0),
         'Sai. Chữ số ngay bên phải hàng đơn vị là $4 < 5$ nên giữ nguyên chữ số hàng đơn vị, được $%s$.' % _fmt_dec_fixed(r_direct_unit, 0))
    ]
    p2 = [
        ('\\True Ở bước đầu của Cách 2, làm tròn số $m$ đến hàng phần mười được kết quả là $%s$' % _fmt_dec_fixed(r_tenth, 1),
         'Đúng. Chữ số hàng phần trăm là $%s \\ge 5$ nên làm tròn đến hàng phần mười được $%s$.' % (d2, _fmt_dec_fixed(r_tenth, 1))),
        ('Ở bước đầu của Cách 2, làm tròn số $m$ đến hàng phần mười được kết quả là $%s$' % _fmt_dec_fixed(Decimal('%d.4' % ip), 1),
         'Sai. Chữ số hàng phần trăm là $%s \\ge 5$ nên phải tăng chữ số hàng phần mười lên $1$, được $%s$.' % (d2, _fmt_dec_fixed(r_tenth, 1)))
    ]
    p3 = [
        ('\\True Kết quả cuối cùng theo Cách 2 là $%s$, lớn hơn kết quả theo Cách 1 là $1$ đơn vị' % _fmt_dec_fixed(r_seq_unit, 0),
         'Đúng. Làm tròn $%s$ đến hàng đơn vị (chữ số phần mười là $5$) được $%s$, lớn hơn $%s$ đúng $1$ đơn vị.' % (_fmt_dec_fixed(r_tenth, 1), _fmt_dec_fixed(r_seq_unit, 0), _fmt_dec_fixed(r_direct_unit, 0))),
        ('Kết quả cuối cùng của Cách 1 và Cách 2 luôn bằng nhau với mọi số thập phân',
         'Sai. Với $m = %s$, Cách 1 cho $%s$ còn Cách 2 cho $%s$. Vì thế khi làm tròn đến một hàng nào đó, ta luôn phải làm tròn trực tiếp từ số ban đầu.' % (sx, _fmt_dec_fixed(r_direct_unit, 0), _fmt_dec_fixed(r_seq_unit, 0)))
    ]
    p4 = [
        ('\\True Làm tròn số $m$ đến hàng phần trăm được $%s$' % _fmt_dec_fixed(r_hund, 2),
         'Đúng. Chữ số hàng phần nghìn là $%s$ nên làm tròn đến hàng phần trăm được $%s$.' % (d3, _fmt_dec_fixed(r_hund, 2))),
        ('Nếu làm tròn $m$ lần lượt qua hàng phần trăm, hàng phần mười rồi đến hàng đơn vị thì kết quả trùng với Cách 1',
         'Sai. Làm tròn đến hàng phần trăm được $%s$, đến hàng phần mười được $%s$ rồi đến hàng đơn vị vẫn là $%s$, khác kết quả $%s$ của Cách 1.' % (_fmt_dec_fixed(r_hund, 2), _fmt_dec_fixed(r_tenth, 1), _fmt_dec_fixed(r_seq2, 0), _fmt_dec_fixed(r_direct_unit, 0)))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
