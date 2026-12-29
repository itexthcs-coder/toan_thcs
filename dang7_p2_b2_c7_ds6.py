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

def bt_dang7_p2_b2_c7_ds6(self):
    # Dạng 7: Thứ tự thực hiện phép tính biểu thức hỗn hợp chứa ngoặc vuông, lũy thừa và chia 0,1
    a = Fraction(random.choice([12, 16, 24]), 10)
    b = Fraction(random.choice([2, 3, 4]), 1)
    p = random.choice([2, 3])
    c = -Fraction(random.choice([15, 25, 35]), 10)
    d = Fraction(random.choice([5, 15, 25]), 10)
    # B = a * 10 - [b^2 + (c - d)] : 0,1 -> let's use p=2: [b^2 + (c - d)] : 0,2
    div = Fraction(2, 10)
    p1 = a * 10
    inner = c - d
    brack = b ** 2 + inner
    p2 = brack / div
    ans = p1 - p2
    sa, sb, sc, sd = _fmt_dec(a), _fmt_dec(b), _fmt_dec(c), _fmt_dec(d)

    noidungcauhoi = ('Cho biểu thức $B = %s \\cdot 10 - [%s^2 + (%s - %s)] : 0,2$. Xét tính đúng, sai của các khẳng định sau:' % (
        sa, sb, sc, sd
    ))
    l1 = [
        ('\\True Giá trị của phép tính trong ngoặc tròn $(%s - %s)$ bằng $%s$' % (sc, sd, _fmt_dec(inner)),
         'Đúng. $(%s - %s) = %s + (%s) = %s$.' % (sc, sd, sc, _fmt_dec(-d), _fmt_dec(inner))),
        ('Giá trị của phép tính trong ngoặc tròn $(%s - %s)$ bằng $%s$' % (sc, sd, _fmt_dec(c + d)),
         'Sai. $%s - %s = %s$.' % (sc, sd, _fmt_dec(inner)))
    ]
    l2 = [
        ('\\True Giá trị của biểu thức trong ngoặc vuông $[%s^2 + (%s - %s)]$ bằng $%s$' % (sb, sc, sd, _fmt_dec(brack)),
         'Đúng. $[%s^2 + (%s)] = %s + (%s) = %s$.' % (sb, _fmt_dec(inner), _fmt_dec(b ** 2), _fmt_dec(inner), _fmt_dec(brack))),
        ('Giá trị trong ngoặc vuông bằng $%s$' % _fmt_dec(2 * b + inner),
         'Sai. Lũy thừa $%s^2 = %s$, không phải $%s \\cdot 2$.' % (sb, _fmt_dec(b ** 2), sb))
    ]
    l3 = [
        ('\\True Kết quả phép chia $[%s^2 + (%s - %s)] : 0,2$ bằng $%s$' % (sb, sc, sd, _fmt_dec(p2)),
         'Đúng. $%s : 0,2 = %s$.' % (_fmt_dec(brack), _fmt_dec(p2))),
        ('Kết quả phép chia $[%s^2 + (%s - %s)] : 0,2$ bằng $%s$' % (sb, sc, sd, _fmt_dec(brack * div)),
         'Sai. Chia cho $0,2$ không phải nhân với $0,2$; kết quả đúng là $%s$.' % _fmt_dec(p2))
    ]
    l4 = [
        ('\\True Giá trị cuối cùng của biểu thức $B$ bằng $%s$' % _fmt_dec(ans),
         'Đúng. $B = %s - %s = %s$.' % (_fmt_dec(p1), _fmt_dec(p2), _fmt_dec(ans))),
        ('Giá trị cuối cùng của biểu thức $B$ bằng $%s$' % _fmt_dec((p1 - brack) / div),
         'Sai. Phải thực hiện phép chia cho $0,2$ trước phép trừ: $B = %s$.' % _fmt_dec(ans))
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
