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

def bt_dang11_p2_b2_c7_ds6(self):
    # Dạng 11: So sánh giá trị hai biểu thức M và N chứa tích, thương các số thập phân âm
    a = -Fraction(random.choice([12, 16, 24]), 10)
    b = -Fraction(random.choice([15, 25, 35]), 10)
    c = Fraction(random.choice([4, 5, 8]), 10)
    # M = a * b + c ; N = (a * 10) : (-c) + b
    vM = a * b + c
    vN = (a * 10) / (-c) + b
    # Ensure vM != vN
    while vM == vN:
        c = c + Fraction(1, 10)
        vM = a * b + c
        vN = (a * 10) / (-c) + b
    sa, sb, sc, sM, sN = _fmt_dec(a), _fmt_dec(b), _fmt_dec(c), _fmt_dec(vM), _fmt_dec(vN)

    noidungcauhoi = ('Cho hai biểu thức $M = (%s) \\cdot (%s) + %s$ và $N = (%s) : (-%s) + (%s)$. Xét tính đúng, sai của các khẳng định sau:' % (
        sa, sb, sc, _fmt_dec(a * 10), sc, sb
    ))
    l1 = [
        ('\\True Biểu thức $M$ có giá trị dương và bằng $%s$' % sM,
         'Đúng. $M = %s + %s = %s > 0$.' % (_fmt_dec(a * b), sc, sM)),
        ('Biểu thức $M$ có giá trị là một số âm',
         'Sai. Tích hai số âm $(%s) \\cdot (%s) = %s > 0$ nên $M = %s > 0$.' % (sa, sb, _fmt_dec(a * b), sM))
    ]
    l2 = [
        ('\\True Giá trị của phép chia $(%s) : (-%s)$ bằng $%s$' % (_fmt_dec(a * 10), sc, _fmt_dec((a * 10) / (-c))),
         'Đúng. Hai số cùng dấu âm chia nhau cho số dương: $(%s) : (-%s) = %s$.' % (_fmt_dec(a * 10), sc, _fmt_dec((a * 10) / (-c)))),
        ('Giá trị của biểu thức $N$ bằng $%s$' % _fmt_dec((a * 10) / c + b),
         'Sai. $(%s) : (-%s) = %s$, suy ra $N = %s + (%s) = %s$.' % (_fmt_dec(a * 10), sc, _fmt_dec((a * 10) / (-c)), _fmt_dec((a * 10) / (-c)), sb, sN))
    ]
    l3 = [
        ('\\True Biểu thức $N$ có giá trị bằng $%s$' % sN,
         'Đúng. $N = %s + (%s) = %s$.' % (_fmt_dec((a * 10) / (-c)), sb, sN)),
        ('Giá trị của $M$ lớn hơn giá trị của $N$' if vM < vN else 'Giá trị của $M$ nhỏ hơn giá trị của $N$',
         'Sai. So sánh $M = %s$ và $N = %s$ cho $M %s N$.' % (sM, sN, '<' if vM < vN else '>'))
    ]
    l4 = [
        ('\\True Hiệu $N - M$ bằng $%s$' % _fmt_dec(vN - vM),
         'Đúng. $N - M = %s - %s = %s$.' % (sN, sM, _fmt_dec(vN - vM))),
        ('Tổng $M + N$ nhỏ hơn $0$',
         'Sai. Vì $M = %s > 0$ và $N = %s > 0$ nên $M + N = %s > 0$.' % (sM, sN, _fmt_dec(vM + vN)))
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
