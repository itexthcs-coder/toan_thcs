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

def bt_dang4_p2_b3_c7_ds6(self):
    # Dạng 4: Làm tròn số nguyên lớn đến hàng nghìn, hàng trăm nghìn và hàng triệu
    m = randint(115, 295)
    t_hund = random.choice([2, 3, 4, 6, 7, 8])
    t_ten = randint(1, 9)
    t_one = random.choice([1, 2, 3, 4, 6, 7, 8, 9])
    rest = randint(100, 999)
    # Construct n = m * 1_000_000 + t_hund*100_000 + t_ten*10_000 + t_one*1_000 + rest
    n = m * 1000000 + t_hund * 100000 + t_ten * 10000 + t_one * 1000 + rest
    dn = Decimal(n)
    r_thous = int(_round_dec(dn, '1E+3'))
    r_hthou = int(_round_dec(dn, '1E+5'))
    r_mill = int(_round_dec(dn, '1E+6'))

    sn = _fmt_int_sep(n)
    sr_thous = _fmt_int_sep(r_thous)
    sr_hthou = _fmt_int_sep(r_hthou)
    sr_mill = _fmt_int_sep(r_mill)
    mill_num = r_mill // 1000000

    noidungcauhoi = ('Cho số tự nhiên $N = %s$. Xét tính đúng, sai của các khẳng định sau:' % sn)
    p1 = [
        ('\\True Làm tròn số $N$ đến hàng nghìn ta được $%s$' % sr_thous,
         'Đúng. Chữ số hàng trăm của $N$ là $%s$ (%s) nên làm tròn đến hàng nghìn được $%s$.' % (str(rest)[0], '$< 5$' if int(str(rest)[0]) < 5 else '$\\ge 5$', sr_thous)),
        ('Làm tròn số $N$ đến hàng nghìn ta được $%s$' % _fmt_int_sep(r_thous + 1000 if int(str(rest)[0]) < 5 else r_thous - 1000),
         'Sai. Chữ số hàng trăm của $N$ là $%s$ nên làm tròn đến hàng nghìn phải là $%s$.' % (str(rest)[0], sr_thous))
    ]
    p2 = [
        ('\\True Làm tròn số $N$ đến hàng trăm nghìn ta được $%s$' % sr_hthou,
         'Đúng. Chữ số hàng chục nghìn là $%s$ (%s) nên làm tròn đến hàng trăm nghìn được $%s$.' % (t_ten, '$< 5$' if t_ten < 5 else '$\\ge 5$', sr_hthou)),
        ('Làm tròn số $N$ đến hàng trăm nghìn ta được $%s$' % _fmt_int_sep(r_hthou + 100000 if t_ten < 5 else r_hthou - 100000),
         'Sai. Chữ số hàng chục nghìn là $%s$ nên kết quả đúng phải là $%s$.' % (t_ten, sr_hthou))
    ]
    p3 = [
        ('\\True Làm tròn số $N$ đến hàng triệu ta được $%s$ triệu (tức là $%s$)' % (_fmt_int_sep(mill_num), sr_mill),
         'Đúng. Chữ số hàng trăm nghìn là $%s$ (%s) nên làm tròn đến hàng triệu được $%s$.' % (t_hund, '$< 5$' if t_hund < 5 else '$\\ge 5$', sr_mill)),
        ('Làm tròn số $N$ đến hàng triệu ta được $%s$ triệu' % _fmt_int_sep(mill_num + 1 if t_hund < 5 else mill_num - 1),
         'Sai. Chữ số hàng trăm nghìn là $%s$ nên làm tròn đến hàng triệu phải là $%s$ triệu.' % (t_hund, _fmt_int_sep(mill_num)))
    ]
    p4 = [
        ('\\True Số $N$ được làm tròn thành $%s$ là kết quả của phép làm tròn đến hàng trăm nghìn' % sr_hthou,
         'Đúng. Số $%s$ có $5$ chữ số $0$ ở tận cùng tương ứng với kết quả làm tròn $N$ đến hàng trăm nghìn.' % sr_hthou),
        ('Nếu viết số $N$ dưới dạng số thập phân với đơn vị triệu là $%s$ triệu rồi làm tròn đến hàng đơn vị thì được kết quả khác với làm tròn $N$ đến hàng triệu' % _fmt_dec_exact(Decimal(n) / Decimal(1000000)),
         'Sai. Làm tròn $%s$ triệu đến hàng đơn vị vẫn cho kết quả $%s$ triệu, trùng với làm tròn $N$ đến hàng triệu.' % (_fmt_dec_exact(Decimal(n) / Decimal(1000000)), _fmt_int_sep(mill_num)))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
