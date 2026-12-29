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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    return s.replace('.', ',')

def _fmt_op(s):
    if s.startswith('-'):
        return '(%s)' % s
    return s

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

def bt_dang20_p2_b2_c7_ds6(self):
    # Dạng 20 (Thực tế - Hình học): Mảnh vườn hình chữ nhật mở rộng thêm phần chiều dài (TikZ cố định tọa độ)
    w = Fraction(random.choice([45, 55, 65]), 10)   # width: 4,5..6,5 m
    l1 = Fraction(random.choice([84, 96, 108]), 10) # original length
    l2 = Fraction(random.choice([25, 35]), 10)      # extension length
    area1 = w * l1
    area2 = w * l2
    total_l = l1 + l2
    total_area = w * total_l
    perim = 2 * (w + total_l)

    sw, sl1, sl2, stot_l = _fmt_dec(w), _fmt_dec(l1), _fmt_dec(l2), _fmt_dec(total_l)
    sa1, sa2, stot_a, sp = _fmt_dec(area1), _fmt_dec(area2), _fmt_dec(total_area), _fmt_dec(perim)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6.6,2.4);\n'
        '\\draw[line width=1pt, dashed] (4.6,0) -- (4.6,2.4);\n'
        '\\node[left=3pt] at (0,1.2) {$%s\\text{ m}$};\n'
        '\\node[below=3pt] at (2.3,0) {$%s\\text{ m}$};\n'
        '\\node[below=3pt] at (5.6,0) {$%s\\text{ m}$};\n'
        '\\node at (2.3,1.2) {Phần $I$};\n'
        '\\node at (5.6,1.2) {Phần $II$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (sw, sl1, sl2)

    noidungcauhoi = ('Một mảnh vườn hình chữ nhật gồm phần đất cũ (Phần $I$) và phần đất mở rộng thêm (Phần $II$) có kích thước như hình vẽ dưới đây. Xét tính đúng, sai của các khẳng định sau:\n%s' % tikz)
    l1_tf = [
        ('\\True Tổng chiều dài của mảnh vườn sau khi mở rộng là $%s\\text{ m}$' % stot_l,
         'Đúng. Tổng chiều dài là $%s + %s = %s\\text{ (m)}$.' % (sl1, sl2, stot_l)),
        ('Tổng chiều dài của mảnh vườn sau khi mở rộng là $%s\\text{ m}$' % _fmt_dec(l1 - l2),
         'Sai. Chiều dài mới là $%s + %s = %s\\text{ (m)}$.' % (sl1, sl2, stot_l))
    ]
    l2_tf = [
        ('\\True Diện tích phần đất cũ (Phần $I$) bằng $%s\\text{ m}^2$' % sa1,
         'Đúng. $S_I = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (sw, sl1, sa1)),
        ('Diện tích phần đất mở rộng (Phần $II$) bằng $%s\\text{ m}^2$' % _fmt_dec(area2 + 1),
         'Sai. $S_{II} = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (sw, sl2, sa2))
    ]
    l3_tf = [
        ('\\True Tổng diện tích cả mảnh vườn tính theo công thức $%s \\cdot %s + %s \\cdot %s$ bằng $%s\\text{ m}^2$' % (sw, sl1, sw, sl2, stot_a),
         'Đúng. Áp dụng tính chất phân phối: $S = %s \\cdot (%s + %s) = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (sw, sl1, sl2, sw, stot_l, stot_a)),
        ('Tổng diện tích cả mảnh vườn bằng $%s\\text{ m}^2$' % _fmt_dec(total_area - 10),
         'Sai. Tổng diện tích đúng bằng $%s\\text{ m}^2$.' % stot_a)
    ]
    l4_tf = [
        ('\\True Chu vi của mảnh vườn hình chữ nhật sau khi mở rộng bằng $%s\\text{ m}$' % sp,
         'Đúng. Chu vi là $2 \\cdot (%s + %s) = %s\\text{ (m)}$.' % (sw, stot_l, sp)),
        ('Chu vi của mảnh vườn sau khi mở rộng bằng $%s\\text{ m}$' % _fmt_dec(w + total_l),
         'Sai. $%s\\text{ m}$ mới chỉ là nửa chu vi; chu vi là $%s\\text{ m}$.' % (_fmt_dec(w + total_l), sp))
    ]
    return _build_tfn_content(noidungcauhoi, [l1_tf, l2_tf, l3_tf, l4_tf])
