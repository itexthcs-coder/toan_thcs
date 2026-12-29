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

def bt_dang8_p2_b2_c7_ds6(self):
    # Dạng 8: Tính và đối chiếu giá trị biểu thức A = (k*x - m) + x : 2 tại hai giá trị x âm và dương
    k = random.choice([2, 3])
    m = Fraction(random.choice([12, 15, 24]), 10)
    x1 = -Fraction(random.choice([12, 14, 16, 18]), 10)
    x2 = -x1
    v1 = (k * x1 - m) + x1 / 2
    v2 = (k * x2 - m) + x2 / 2
    sx1, sx2, sm, sv1, sv2 = _fmt_dec(x1), _fmt_dec(x2), _fmt_dec(m), _fmt_dec(v1), _fmt_dec(v2)

    noidungcauhoi = ('Cho biểu thức $A = (%sx - %s) + x : 2$. Xét tính đúng, sai của các khẳng định sau:' % (k, sm))
    l1 = [
        ('\\True Khi $x = %s$, giá trị của $%sx - %s$ bằng $%s$' % (sx1, k, sm, _fmt_dec(k * x1 - m)),
         'Đúng. $%s \\cdot (%s) - %s = %s - %s = %s$.' % (k, sx1, sm, _fmt_dec(k * x1), sm, _fmt_dec(k * x1 - m))),
        ('Khi $x = %s$, giá trị của $%sx - %s$ bằng $%s$' % (sx1, k, sm, _fmt_dec(k * x1 + m)),
         'Sai. $%s \\cdot (%s) - %s = %s$.' % (k, sx1, sm, _fmt_dec(k * x1 - m)))
    ]
    l2 = [
        ('\\True Giá trị của biểu thức $A$ tại $x = %s$ là $%s$' % (sx1, sv1),
         'Đúng. Tại $x = %s$, $A = (%s) + (%s) : 2 = %s + (%s) = %s$.' % (sx1, _fmt_dec(k * x1 - m), sx1, _fmt_dec(k * x1 - m), _fmt_dec(x1 / 2), sv1)),
        ('Giá trị của biểu thức $A$ tại $x = %s$ là $%s$' % (sx1, _fmt_dec(-v1)),
         'Sai. Tại $x = %s$, $A = %s < 0$.' % (sx1, sv1))
    ]
    l3 = [
        ('\\True Giá trị của biểu thức $A$ tại $x = %s$ là $%s$' % (sx2, sv2),
         'Đúng. Tại $x = %s$, $A = (%s \\cdot %s - %s) + %s : 2 = %s + %s = %s$.' % (sx2, k, sx2, sm, sx2, _fmt_dec(k * x2 - m), _fmt_dec(x2 / 2), sv2)),
        ('Hai giá trị của $A$ tại $x = %s$ và tại $x = %s$ là hai số đối nhau' % (sx1, sx2),
         'Sai. Tại $x = %s$ thì $A = %s$; tại $x = %s$ thì $A = %s$, không đối nhau (vì có hằng số $-%s$).' % (sx1, sv1, sx2, sv2, sm))
    ]
    l4 = [
        ('\\True Giá trị của $A$ tại $x = 0$ bằng $-%s$' % sm,
         'Đúng. Thay $x = 0$ ta được $A = (0 - %s) + 0 : 2 = -%s$.' % (sm, sm)),
        ('Khi $x = 0$ thì biểu thức $A$ bằng $0$',
         'Sai. Khi $x = 0$, $A = -%s$.' % sm)
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
