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

def bt_dang14_p2_b2_c7_ds6(self):
    # Dạng 14: Phân tích phương trình thương với ẩn ở số bị chia hoặc số chia: (a - x) : b = -c
    b = Fraction(random.choice([4, 5, 8]), 10)
    c = -Fraction(random.choice([15, 25, 35]), 10)
    a = Fraction(random.choice([12, 16, 24]), 10)
    # (a - x) : b = c  -> a - x = b * c -> x = a - b * c
    rhs = b * c
    x_val = a - rhs
    sa, sb, sc, sx = _fmt_dec(a), _fmt_dec(b), _fmt_dec(c), _fmt_dec(x_val)

    noidungcauhoi = ('Cho đẳng thức $(%s - x) : %s = %s$. Xét tính đúng, sai của các khẳng định sau:' % (sa, sb, sc))
    l1 = [
        ('\\True Giá trị của hiệu $(%s - x)$ bằng $%s$' % (sa, _fmt_dec(rhs)),
         'Đúng. $%s - x = (%s) \\cdot %s = %s$.' % (sa, sc, sb, _fmt_dec(rhs))),
        ('Giá trị của hiệu $(%s - x)$ bằng $%s$' % (sa, _fmt_dec(c / b)),
         'Sai. Phải lấy thương nhân với số chia: $%s - x = (%s) \\cdot %s = %s$.' % (sa, sc, sb, _fmt_dec(rhs)))
    ]
    l2 = [
        ('\\True Giá trị của $x$ tìm được bằng $%s$' % sx,
         'Đúng. Từ $%s - x = %s$ suy ra $x = %s - (%s) = %s$.' % (sa, _fmt_dec(rhs), sa, _fmt_dec(rhs), sx)),
        ('Giá trị của $x$ tìm được bằng $%s$' % _fmt_dec(a + rhs),
         'Sai. Phải trừ đi số âm: $x = %s - (%s) = %s$.' % (sa, _fmt_dec(rhs), sx))
    ]
    l3 = [
        ('\\True Nếu thay $x = %s$ vào vế trái, biểu thức trong ngoặc nhận giá trị âm' % sx,
         'Đúng. Khi $x = %s$, $%s - %s = %s < 0$.' % (sx, sa, sx, _fmt_dec(rhs))),
        ('Số $x$ tìm được là một số thập phân âm',
         'Sai. $x = %s > 0$.' % sx)
    ]
    l4 = [
        ('\\True Giá trị $x$ vừa tìm được thỏa mãn $%s < x < %s$' % (_fmt_dec(x_val - Fraction(1, 2)), _fmt_dec(x_val + Fraction(1, 2))),
         'Đúng. Vì $%s < %s < %s$.' % (_fmt_dec(x_val - Fraction(1, 2)), sx, _fmt_dec(x_val + Fraction(1, 2)))),
        ('Nếu tăng $x$ thêm $1$ đơn vị thì vế trái của đẳng thức ban đầu vẫn giữ nguyên dấu âm' if (a - (x_val + 1)) / b > 0 else
         'Nếu thay $x$ bởi số đối của nó thì $(%s - x) : %s$ nhận giá trị âm' % (sa, sb),
         'Sai. Khi thay $x$ bởi $-%s$, ta có $(%s - (-%s)) : %s = %s : %s > 0$.' % (sx, sa, sx, sb, _fmt_dec(a + x_val), sb))
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
